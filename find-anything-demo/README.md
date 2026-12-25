# Find Anything in a Photo Just by Typing Its Name

Runs on a Tesla T4. `find.py` takes a photo and the words to look for, and saves `result.jpg` with boxes. The spoken opening and closing are in [`transcript.md`](transcript.md).

> Not run yet. Do one full run before recording.

## Before you record

Do one full run. If something is missed, lower `threshold=0.2` in `find.py` to `0.1`. If there are wrong boxes, raise it to `0.3`.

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

### 2. Pull the model

```bash
hf download google/owlv2-base-patch16-ensemble
```

Explain: the model is OWLv2 from Google. We use Hugging Face here because `find.py` loads it with Transformers.

### 3. Get the photo

```bash
curl -L -A "demo" -o photo.jpg "https://commons.wikimedia.org/wiki/Special:FilePath/Fruits_in_the_table.jpg?width=1280"
python3 -m http.server 8000 --bind 127.0.0.1 &
```

Open http://localhost:8000/photo.jpg in the browser. If the GPU machine is remote, first run this on your laptop:

```bash
ssh -L 8000:localhost:8000 <user>@<gpu-machine>
```

Explain: a free (CC0) photo from [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Fruits_in_the_table.jpg). Ask students what they can spot.

### 4. Show the code

```bash
cat find.py
```

| Point at | Explain |
| --- | --- |
| `words` | What to look for comes from what we type. |
| `pipeline(...)` | One line loads the model. |
| `detector(...)` | It returns a label, a score and a box for each match. |

### 5. Find the obvious things

```bash
python find.py photo.jpg "pineapple" "banana" "orange"
```

Open http://localhost:8000/result.jpg, and refresh it after each run.

### 6. Find the hidden things

```bash
python find.py photo.jpg "elephant" "teapot" "boot"
```

Explain: these are small and in the background. No retraining, only different words.

### 7. Use a description

```bash
python find.py photo.jpg "glass bowl" "picture frame"
```

### 8. Ask for something that isn't there

```bash
python find.py photo.jpg "laptop"
```

Explain: ideally it finds nothing. If it draws a box, use that to show that models can be wrong and what the score means.

When you finish, stop the web server with `kill %1`.
