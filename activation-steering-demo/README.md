# I Hacked an AI's Brain With 20 Lines of Python (No Training, No Prompt)

**Alternate titles:**
- I Made an AI Obsessed With Pizza Without Changing Its Prompt
- Steering Vectors Explained: Control an LLM From the Inside

`demo.py` is 20 lines. The example sentences live in `pizza.txt` and `other.txt`.

> Not run yet. Do the rehearsal before you record.

## Part A: Setup (before recording)

```bash
nvidia-smi    # the GPU is visible
git clone -b lambda-microvm-demo https://github.com/learnwithraghu/cloud-ai-demos.git
cd cloud-ai-demos/activation-steering-demo
python3 -m venv .venv && source .venv/bin/activate
```

## Part B: Rehearse

Run the commands in Part C once, then try other strengths. The number after `demo.py` is the strength:

```bash
python demo.py 0.5
python demo.py 1
python demo.py 2
python demo.py 4
```

Record with the lowest strength that talks about pizza and still makes sense. No pizza: go higher. Gibberish: go lower. The default is 1.5, a starting guess.

## Part C: Record

### Opening (headshot, about 1 minute)

> "What if you could change what an AI thinks, without training it and without changing your prompt?
> Every time a model reads a word, it turns it into a long list of numbers. You can think of that as its thoughts.
> And if thoughts are numbers, we can do math on them.
> Today we'll find the numbers that mean 'pizza', push them into the model's head, and watch what happens when we ask about something completely different.
> Let's practice hands on with a quick demo in KodeKloud Lab—your personal practice playground, where you learn by practicing and learn by doing, just like this."

### 1. Get the tools and the model (on screen)

```bash
pip install -r requirements.txt
hf download Qwen/Qwen2.5-1.5B-Instruct
```

> "Two commands. The first installs PyTorch and Transformers. The second pulls a small open model from Hugging Face onto our machine."

Both were probably cached in rehearsal, so they finish quickly. For a real download on camera, rehearse on a different machine.

### 2. The examples

```bash
cat pizza.txt
cat other.txt
```

> "A few sentences about pizza, a few about anything else. This isn't training. It's just examples."

### 3. The 20 lines

```bash
cat demo.py
```

| Point at | Say |
| --- | --- |
| `thoughts()` | "Every word becomes a list of numbers inside the model. We average them at one middle layer." |
| `vector = ...` | "Pizza thoughts minus other thoughts. What's left is our steering vector." |
| `register_forward_hook` | "While the model answers, we add that vector. No weights change." |

### 4. Run it

```bash
python demo.py
```

> After the normal answer: "A sensible answer. Now here's the steering vector, just a list of numbers."

Press Enter, then:

> "Same model, same question. Watch what it talks about now."

### 5. Turn the knob

```bash
python demo.py 4     # too much
python demo.py -1.5  # push away from pizza
```

> "Push too hard and see what happens. Push the other way and we subtract pizza instead."

Negative steering may look like a normal answer, so don't promise a dramatic change.

### Closing (headshot)

> "We changed an AI's behaviour with one vector: no training, no prompt tricks, no new weights.
> Researchers use this same idea to study what models know and to nudge how they behave.
> If you'd like to go deeper, do check out our detailed courses on KodeKloud, where you can practise these topics with hands-on labs. Visit kodekloud.com to explore the courses and start learning by doing.
> Tell me in the comments: what should we make the AI obsessed with next?
> Thanks for watching, and I'll see you in the next video."
