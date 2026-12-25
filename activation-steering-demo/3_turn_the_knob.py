"""Turn the steering strength up, down and negative, and watch the answer change."""
import argparse

from steering import ask, build_vector, load, steering

parser = argparse.ArgumentParser()
parser.add_argument("--layer", type=int, default=14)
parser.add_argument("--strengths", type=float, nargs="+", default=[0, 0.15, 0.3, 0.45, 1.0, -0.3])
parser.add_argument("--question", default="How do I learn Python?")
args = parser.parse_args()

tok, model = load()
pizza_avg, other_avg, size = build_vector(tok, model, args.layer)
diff = pizza_avg - other_avg
unit = diff / diff.norm()

print(f"\nQuestion: {args.question}")
for strength in args.strengths:
    with steering(model, args.layer, strength * size * unit):
        answer = ask(tok, model, args.question)
    print(f"\n=== strength {strength:+.2f} | layer {args.layer} ===\n{answer}")
