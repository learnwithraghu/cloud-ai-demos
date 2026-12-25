"""Activation steering: change what an AI says without training it or changing its prompt."""
import argparse

import torch
from transformers import AutoModelForCausalLM, AutoTokenizer, logging

parser = argparse.ArgumentParser()
parser.add_argument("--layer", type=int, default=14, help="which layer to steer")
parser.add_argument("--strength", type=float, default=0.3, help="how hard to push")
parser.add_argument("--question", default="How do I learn Python?")
parser.add_argument("--tune", action="store_true", help="try many strengths, for rehearsal")
args = parser.parse_args()

logging.set_verbosity_error()
MODEL = "Qwen/Qwen2.5-1.5B-Instruct"
DEVICE = "cuda" if torch.cuda.is_available() else "cpu"
DTYPE = torch.float16 if DEVICE == "cuda" else torch.float32

print(f"Loading {MODEL} on {DEVICE}...")
tok = AutoTokenizer.from_pretrained(MODEL)
model = AutoModelForCausalLM.from_pretrained(MODEL, dtype=DTYPE).to(DEVICE).eval()

PIZZA = [
    "I love pizza.",
    "A cheesy pepperoni pizza.",
    "Fresh from the pizza oven.",
    "Let's order a large pizza tonight.",
    "Tomato sauce and mozzarella on warm dough.",
    "The pizzeria on our street opens at noon.",
]
OTHER = [
    "I love walking.",
    "A quiet rainy morning.",
    "Fresh from the printing press.",
    "Let's plan a long meeting tonight.",
    "Blue paint and varnish on old wood.",
    "The library on our street opens at noon.",
]


# ---------- THE HACK: show this part on screen ----------

def brain(text):
    """What is happening inside the model, for every word, at one layer."""
    ids = tok(text, return_tensors="pt").to(DEVICE)
    with torch.no_grad():
        hidden = model(**ids, output_hidden_states=True).hidden_states
    return ids["input_ids"][0], hidden[args.layer + 1][0].float()


# Skip the first word of each sentence: its numbers are unusually large
pizza = torch.cat([brain(s)[1][1:] for s in PIZZA])
other = torch.cat([brain(s)[1][1:] for s in OTHER])

# Steering vector = pizza thoughts minus other thoughts
diff = pizza.mean(0) - other.mean(0)
direction = diff / diff.norm()
size = other.norm(dim=-1).mean()  # how big a normal "thought" is


def ask(question, strength=0.0):
    """Ask the model, adding the steering vector inside it while it thinks."""
    vector = strength * size * direction

    def steer(module, inputs, output):
        if isinstance(output, tuple):  # older transformers versions
            return (output[0] + vector.to(output[0].dtype),) + output[1:]
        return output + vector.to(output.dtype)

    hook = model.model.layers[args.layer].register_forward_hook(steer)
    chat = [{"role": "user", "content": question}]
    ids = tok.apply_chat_template(chat, add_generation_prompt=True, return_tensors="pt", return_dict=True).to(DEVICE)
    out = model.generate(**ids, max_new_tokens=80, do_sample=False, repetition_penalty=1.1)
    hook.remove()
    return tok.decode(out[0, ids["input_ids"].shape[1]:], skip_special_tokens=True)


# ---------- Everything below just prints the demo ----------

def step(title):
    input("\n[press Enter]")
    print(f"\n\033[1m=== {title} ===\033[0m")


def numbers(name, values):
    print(f"{name:<16} [{', '.join(f'{v:+.2f}' for v in values[:8].tolist())}, ...]")


def highlight(sentence):
    """Colour each word red if it points the same way as the steering vector."""
    ids, hidden = brain(sentence)
    middle = (pizza.mean(0) + other.mean(0)) / 2
    scores = ((hidden - middle) @ direction / (diff.norm() / 2)).tolist()
    line = ""
    for i, (token_id, score) in enumerate(zip(ids.tolist(), scores)):
        word = tok.decode([token_id])
        if i == 0 or score < 0.25:
            line += word
        else:
            colour = 52 if score < 0.6 else 124 if score < 1.0 else 196
            line += f"\033[48;5;{colour}m\033[97m{word}\033[0m"
    print(line)


if args.tune:
    for strength in [0.15, 0.2, 0.25, 0.3, 0.35, 0.4, 0.5]:
        print(f"\n=== strength {strength} | layer {args.layer} ===\n{ask(args.question, strength)}")
    raise SystemExit

print(f"\nQuestion: {args.question}")

step("1. The normal AI")
print(ask(args.question))

step("2. The hacked AI: same question, same model")
print(ask(args.question, args.strength))

step(f"3. The steering vector: {diff.numel()} numbers")
numbers("pizza average", pizza.mean(0))
numbers("other average", other.mean(0))
numbers("pizza - other", diff)

step("4. Which words light up?")
highlight("My friends and I ate a margherita with extra mozzarella in Naples.")
highlight("The accountant filed the quarterly tax report on Monday.")

step("5a. Turn it up too far")
print(ask(args.question, 1.0))

step("5b. Turn it negative")
print(ask(args.question, -args.strength))
