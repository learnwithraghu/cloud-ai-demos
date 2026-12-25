import sys, torch
from transformers import AutoModelForCausalLM, AutoTokenizer
name = "Qwen/Qwen2.5-1.5B-Instruct"
tok = AutoTokenizer.from_pretrained(name)
model = AutoModelForCausalLM.from_pretrained(name, dtype=torch.float16).to("cuda")
@torch.no_grad()
def thoughts(file):  # average activity inside layer 14 while reading a file
    ids = tok(open(file).read(), return_tensors="pt").to("cuda")
    return model(**ids, output_hidden_states=True).hidden_states[15][0, 1:].float().mean(0)
vector = (thoughts("pizza.txt") - thoughts("other.txt")).half()  # the steering vector
strength = float(sys.argv[1]) if len(sys.argv) > 1 else 1.5
def ask():
    chat = [{"role": "user", "content": "How do I learn Python?"}]
    ids = tok.apply_chat_template(chat, add_generation_prompt=True, return_tensors="pt", return_dict=True).to("cuda")
    out = model.generate(**ids, max_new_tokens=80, do_sample=False, repetition_penalty=1.1)
    print(tok.decode(out[0][ids["input_ids"].shape[1]:], skip_special_tokens=True))
print("\n--- NORMAL ---"); ask()
input(f"\nSteering vector: {len(vector)} numbers, starting {vector[:5].tolist()}  [Enter]")
model.model.layers[14].register_forward_hook(lambda module, args, output: output + strength * vector)
print("\n--- HACKED ---"); ask()
