# I Hacked an AI's Brain With 20 Lines of Python (No Training, No Prompt)

**Alternate titles:**
- I Made an AI Obsessed With Pizza Without Changing Its Prompt
- Steering Vectors Explained: Control an LLM From the Inside

One script, `demo.py`. It pauses between steps, so you talk, press Enter, and talk again.

> Not run yet. Do the rehearsal below before you record.

## Part A: Setup (before recording)

On the T4 machine:

```bash
# 1. Check the GPU is visible
nvidia-smi

# 2. Get the code
git clone -b lambda-microvm-demo https://github.com/learnwithraghu/cloud-ai-demos.git
cd cloud-ai-demos/activation-steering-demo

# 3. Install
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt

# 4. Rehearse (the first run also downloads the model)
python demo.py --tune
```

The first line printed by the script must end in `on cuda`.

## Part B: Pick the strength (before recording)

`--tune` answers the question at seven strengths. Choose the lowest one that talks about pizza and still makes sense.

| What you see | Do this |
| --- | --- |
| No pizza anywhere | `python demo.py --tune --layer 10`, then try `--layer 18` |
| Gibberish | Use a lower strength |
| A good answer at, say, 0.35 | Record with `--strength 0.35` |

Then run the full demo once, pressing Enter through every step:

```bash
python demo.py --strength 0.3
```

## Part C: Record

Total: about 7 minutes on camera plus your opening and closing.

### Opening (headshot, about 1 minute)

> "What if you could change what an AI thinks, without training it and without changing your prompt?
> Every time a model reads a word, it turns it into a long list of numbers. You can think of that as its thoughts.
> And if thoughts are numbers, we can do math on them.
> Today we'll find the numbers that mean 'pizza', push them into the model's head, and watch what happens when we ask about something completely different.
> Let's practice hands on with a quick demo in KodeKloud Lab—your personal practice playground, where you learn by practicing and learn by doing, just like this."

### Screen 1: the code (about 1.5 minutes)

Open `demo.py` and show only the section marked **THE HACK**.

| Point at | Say |
| --- | --- |
| `PIZZA` and `OTHER` lists | "Six sentences about pizza, six about anything else. This isn't training. It's just examples." |
| `brain()` | "This reads the model's thoughts for each word, at one layer in the middle." |
| `diff = ...` | "Average the pizza thoughts, subtract the other thoughts. What's left is pizza. That's our steering vector." |
| `steer()` | "And this adds it back while the model is answering. No weights change." |

### Screen 2: run it (about 4.5 minutes)

```bash
clear
python demo.py --strength 0.3
```

| Step | On screen | Say |
| --- | --- | --- |
| 1 | Normal answer | "We ask how to learn Python. A sensible answer, as you'd expect." |
| 2 | Hacked answer | Before Enter: "Same model, same question. I'm only adding the vector." Then read the pizza part aloud. |
| 3 | Rows of numbers | "This is all the hack is. Each thought has this many numbers, here are the first eight, and the last row is the difference." |
| 4 | Words highlighted red | "Red means the word points the same way as our vector. Compare the food sentence with the tax sentence." |
| 5a | Very strong steering | Before Enter: "What if we push much harder?" Then react to what you see. |
| 5b | Negative steering | "And if we subtract pizza instead of adding it? Let's see." |

Negative steering pushes away from pizza. It may look like a normal answer, so don't promise a dramatic change.

### Closing (headshot)

> "We changed an AI's behaviour with one vector: no training, no prompt tricks, no new weights.
> Researchers use this same idea to study what models know and to nudge how they behave.
> If you'd like to go deeper, do check out our detailed courses on KodeKloud, where you can practise these topics with hands-on labs. Visit kodekloud.com to explore the courses and start learning by doing.
> Tell me in the comments: what should we make the AI obsessed with next?
> Thanks for watching, and I'll see you in the next video."

## Note on the title

The part marked THE HACK is longer than 20 lines on screen because of the example sentences. The core, building the vector and adding it, is about 10 lines.
