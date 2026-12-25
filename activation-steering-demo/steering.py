"""Shared helpers for steps 2 and 3. Same maths as 1_hack.py."""
from contextlib import contextmanager

import torch
from transformers import AutoModelForCausalLM, AutoTokenizer, logging

logging.set_verbosity_error()

MODEL = "Qwen/Qwen2.5-1.5B-Instruct"
DEVICE = "cuda" if torch.cuda.is_available() else "cpu"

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


def load():
    tok = AutoTokenizer.from_pretrained(MODEL)
    dtype = torch.float16 if DEVICE == "cuda" else torch.float32
    model = AutoModelForCausalLM.from_pretrained(MODEL, dtype=dtype).to(DEVICE).eval()
    return tok, model


def activations(tok, model, text, layer):
    """One row of numbers per token: the output of one layer."""
    ids = tok(text, return_tensors="pt").to(DEVICE)
    with torch.no_grad():
        hidden = model(**ids, output_hidden_states=True).hidden_states
    return ids["input_ids"][0], hidden[layer + 1][0].float()


def build_vector(tok, model, layer):
    """Return the two averages and the typical size of an activation."""
    # The first token has unusually large values, so leave it out
    pizza = torch.cat([activations(tok, model, t, layer)[1][1:] for t in PIZZA])
    other = torch.cat([activations(tok, model, t, layer)[1][1:] for t in OTHER])
    return pizza.mean(0), other.mean(0), other.norm(dim=-1).mean()


@contextmanager
def steering(model, layer, vector):
    """Add `vector` to one layer's output for as long as the block runs."""

    def hook(module, inputs, output):
        if isinstance(output, tuple):  # older transformers versions
            return (output[0] + vector.to(output[0].dtype),) + output[1:]
        return output + vector.to(output.dtype)

    handle = model.model.layers[layer].register_forward_hook(hook)
    try:
        yield
    finally:
        handle.remove()


def ask(tok, model, question):
    chat = [{"role": "user", "content": question}]
    ids = tok.apply_chat_template(
        chat, add_generation_prompt=True, return_tensors="pt", return_dict=True
    ).to(DEVICE)
    out = model.generate(**ids, max_new_tokens=80, do_sample=False, repetition_penalty=1.1)
    return tok.decode(out[0, ids["input_ids"].shape[1]:], skip_special_tokens=True)
