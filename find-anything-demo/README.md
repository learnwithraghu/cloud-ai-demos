# Find Anything in a Photo Just by Typing Its Name

Runs on a Tesla T4. `find.py` takes a photo and the words to look for, and saves `result.jpg` with boxes. The spoken opening and closing are in [`transcript.md`](transcript.md).

> Not run yet. Do one full run before recording.

## Before you record

- Take a photo of your own desk with a few clear objects (cup, keyboard, headphones, phone). Copy it to the GPU machine as `photo.jpg`. Don't include faces, screens with private text or documents.
- Do one full run and choose words that work.
- Decide how you'll show `result.jpg`: VS Code over SSH or Jupyter both open images.

If something is missed, lower `threshold=0.2` in `find.py` to `0.1`. If there are wrong boxes, raise it to `0.3`.

Then record from a new, empty folder so that setup happens on camera.

## Demo (on camera, about 5 minutes)

### 1. Set up

```bash
nvidia-smi
git clone -b lambda-microvm-demo https://github.com/learnwithraghu/cloud-ai-demos.git
cd cloud-ai-demos/find-anything-demo
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
```

Then copy your `photo.jpg` into this folder.

### 2. Pull the model

```bash
hf download google/owlv2-base-patch16-ensemble
```

Explain: the model is OWLv2 from Google. We use Hugging Face here because `find.py` loads it with Transformers.

### 3. Show the photo

Open `photo.jpg`. Ask students what they would search for.

### 4. Show the code

```bash
cat find.py
```

| Point at | Explain |
| --- | --- |
| `words` | What to look for comes from what we type. |
| `pipeline(...)` | One line loads the model. |
| `detector(...)` | It returns a label, a score and a box for each match. |

### 5. Find things

```bash
python find.py photo.jpg "cup" "keyboard"
```

Open `result.jpg`.

### 6. Change the words

```bash
python find.py photo.jpg "headphones" "something to write with"
```

Explain: no retraining, only different words. Try a description such as "red cup".

### 7. Ask for something that isn't there

```bash
python find.py photo.jpg "elephant"
```

Explain: ideally it finds nothing. If it draws a box, use that to show that models can be wrong and what the score means.

## No photo to hand?

For rehearsal, use this sample with two cats and two remotes, common in Hugging Face examples:

```bash
curl -o photo.jpg http://images.cocodataset.org/val2017/000000039769.jpg
python find.py photo.jpg "cat" "remote control"
```

Use your own photo in the video, so there is no question about rights to the image.
