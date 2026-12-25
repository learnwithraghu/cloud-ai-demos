import sys
from PIL import Image, ImageDraw, ImageFont, ImageOps
from transformers import pipeline

photo, words = sys.argv[1], sys.argv[2:]  # python find.py photo.jpg "cat" "remote control"
detector = pipeline("zero-shot-object-detection", model="google/owlv2-base-patch16-ensemble", device="cuda")
image = ImageOps.exif_transpose(Image.open(photo)).convert("RGB")  # keep phone photos upright
draw, size = ImageDraw.Draw(image), max(image.width // 50, 16)
for found in detector(image, candidate_labels=words, threshold=0.2):
    box, text = list(found["box"].values()), f"{found['label']} {found['score']:.0%}"
    draw.rectangle(box, outline="red", width=size // 4)
    draw.text(box[:2], text, fill="yellow", font=ImageFont.load_default(size), stroke_width=2, stroke_fill="black")
    print(text)
image.save("result.jpg")
