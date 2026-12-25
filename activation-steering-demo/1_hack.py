"""Hack an AI's brain: change its answers without training and without a prompt."""
import torch
from transformers import AutoModelForCausalLM, AutoTokenizer

from steering import OTHER, PIZZA  # the example sentences

MODEL = "Qwen/Qwen2.5-1.5B-Instruct"
LAYER, STRENGTH = 14, 0.3

tok = AutoTokenizer.from_pretrained(MODEL)
model = AutoModelForCausalLM.from_pretrained(MODEL, dtype=torch.float16).to("cuda").eval()

# 1. Read the model's "brain activity" for a sentence, at one layer
def brain(text):
    ids = tok(text, return_tensors="pt").to("cuda")
    with torch.no_grad():
        return model(**ids, output_hidden_states=True).hidden_states[LAYER + 1][0, 1:].float()

# 2. Steering vector = pizza activity minus non-pizza activity
pizza = torch.cat([brain(t) for t in PIZZA])
other = torch.cat([brain(t) for t in OTHER])
diff = pizza.mean(0) - other.mean(0)
vector = STRENGTH * other.norm(dim=-1).mean() * diff / diff.norm()

# 3. Add the vector inside the model while it is thinking
def steer(module, inputs, output):
    if isinstance(output, tuple):  # older transformers versions
        return (output[0] + vector.to(output[0].dtype),) + output[1:]
    return output + vector.to(output.dtype)

def ask(question):
    chat = [{"role": "user", "content": question}]
    ids = tok.apply_chat_template(chat, add_generation_prompt=True, return_tensors="pt", return_dict=True).to("cuda")
    out = model.generate(**ids, max_new_tokens=80, do_sample=False, repetition_penalty=1.1)
    return tok.decode(out[0, ids["input_ids"].shape[1]:], skip_special_tokens=True)

question = "How do I learn Python?"
print("\n=== NORMAL BRAIN ===\n" + ask(question))
model.model.layers[LAYER].register_forward_hook(steer)
print("\n=== HACKED BRAIN ===\n" + ask(question))
