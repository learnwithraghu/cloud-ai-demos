# I Hacked an AI's Brain With 20 Lines of Python (No Training, No Prompt)

**Alternate titles:**
- I Made an AI Obsessed With Pizza Without Changing Its Prompt
- Steering Vectors Explained: Control an LLM From the Inside

Runs on a Tesla T4. The spoken opening and closing are in [`transcript.md`](transcript.md).

## Before you record

Do one full run of the steps below, then pick the strength. The number after `demo.py` is the strength:

```bash
python demo.py 0.5
python demo.py 1
python demo.py 2
python demo.py 4
```

Use the lowest one that talks about pizza and still makes sense. No pizza: go higher. Gibberish: go lower. The default, 1.5, is an untested guess.

Then record from a new, empty folder so that setup happens on camera.

## Demo (on camera, about 6 minutes)

### 1. Set up

```bash
nvidia-smi
git clone -b lambda-microvm-demo https://github.com/learnwithraghu/cloud-ai-demos.git
cd cloud-ai-demos/activation-steering-demo
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
```

Explain: one GPU, a clean Python environment, PyTorch and Transformers. Cut any long wait in editing.

### 2. Pull the model

```bash
hf download Qwen/Qwen2.5-1.5B-Instruct
```

Explain: a small open model from Hugging Face, now on our own machine. It finishes quickly if you downloaded it in rehearsal.

### 3. Show the examples

```bash
cat pizza.txt
cat other.txt
```

Explain: a few sentences about pizza, a few about anything else. These are examples, not training data.

### 4. Show the code

```bash
cat demo.py
```

| Point at | Explain |
| --- | --- |
| `thoughts()` | Words become numbers inside the model. We average them at one middle layer. |
| `vector = ...` | Pizza minus other. This is the steering vector. |
| `register_forward_hook` | The vector is added while the model answers. No weights change. |

### 5. Run it

```bash
python demo.py
```

Show the normal answer and the first numbers of the vector. Press Enter, then read the hacked answer aloud.

### 6. Turn the knob

```bash
python demo.py 4
python demo.py -1.5
```

Explain: the first pushes much harder; the second subtracts pizza. The negative one may look like a normal answer, so don't promise a big change.
