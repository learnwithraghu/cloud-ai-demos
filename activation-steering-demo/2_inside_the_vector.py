"""Open up the steering vector: what it is, and what it "lights up" on."""
import argparse

from steering import activations, build_vector, load

parser = argparse.ArgumentParser()
parser.add_argument("--layer", type=int, default=14)
parser.add_argument("--text", help="your own sentence to highlight")
args = parser.parse_args()

tok, model = load()


def show(name, values):
    print(f"{name:<14} [{', '.join(f'{v:+.2f}' for v in values[:8].tolist())}, ...]")


pizza_avg, other_avg, _ = build_vector(tok, model, args.layer)
diff = pizza_avg - other_avg

print(f"\n=== 1. A thought is just a list of {diff.numel()} numbers (layer {args.layer}) ===")
show("pizza average", pizza_avg)
show("other average", other_avg)

print("\n=== 2. Subtract them: that's the steering vector ===")
show("pizza - other", diff)

print("\n=== 3. Which words point the same way as the vector? ===")
print("Brighter red = more 'pizza' inside the model\n")

unit = diff / diff.norm()
middle = (pizza_avg + other_avg) / 2
half_gap = diff.norm() / 2  # score 1.0 = as pizza as the average pizza word

sentences = [args.text] if args.text else [
    "My friends and I ate a margherita with extra mozzarella in Naples.",
    "The accountant filed the quarterly tax report on Monday.",
    "After the football match we grabbed a slice and some garlic bread.",
]
for text in sentences:
    ids, hidden = activations(tok, model, text, args.layer)
    scores = ((hidden - middle) @ unit / half_gap).tolist()
    line = ""
    for i, (token_id, score) in enumerate(zip(ids.tolist(), scores)):
        word = tok.decode([token_id])
        if i == 0 or score < 0.25:  # the first token is not scored
            line += word
        else:
            colour = 52 if score < 0.6 else 124 if score < 1.0 else 196
            line += f"\033[48;5;{colour}m\033[97m{word}\033[0m"
    print(line + "\n")
