# YouTube Demo: Activation Steering (Tesla T4)

**YouTube title (main):** I Hacked an AI's Brain With 20 Lines of Python (No Training, No Prompt)

**Alternate titles:**
- I Made an AI Obsessed With Pizza Without Changing Its Prompt
- Steering Vectors Explained: Control an LLM From the Inside

A 5–7 minute local demo. We find the direction inside a model that means "pizza", then add it while the model is answering an unrelated question.

> The code has not been run yet. The layer and strength values are starting guesses; tune them before recording.

## The idea in one line

```text
steering vector = average activations (pizza sentences) - average activations (other sentences)
```

No weights change and the prompt stays the same. We only add that vector to the output of one layer.

## Setup on the T4

```bash
cd activation-steering-demo
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
```

The first run downloads `Qwen/Qwen2.5-1.5B-Instruct` from Hugging Face, so do it before recording.

## Demo flow

| Time | Command | What to say |
| --- | --- | --- |
| 0:00–1:30 | `python 1_hack.py` | Same question, two brains. |
| 1:30–3:00 | Walk through `1_hack.py` | Read activity, subtract, add it back. |
| 3:00–5:00 | `python 2_inside_the_vector.py` | The vector is only numbers. Watch which words light up. |
| 5:00–6:30 | `python 3_turn_the_knob.py` | A little, a lot, too much, and negative. |

Let viewers pick a sentence to highlight:

```bash
python 2_inside_the_vector.py --text "We had dough balls and basil for dinner."
```

## Tuning before recording

```bash
python 3_turn_the_knob.py --layer 14 --strengths 0.2 0.25 0.3 0.35 0.4
```

- No pizza in the answer: raise the strength, or try `--layer 10` or `--layer 18`.
- Gibberish: lower the strength.
- Put the best values in `LAYER, STRENGTH` at the top of `1_hack.py`.
- `2_inside_the_vector.py` and `3_turn_the_knob.py` take `--layer`; use the same one.
