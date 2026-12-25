# Studio transcript: Find Anything in a Photo Just by Typing Its Name

## Opening

What if you could search a photo the way you search the web?

Type "pineapple", and a box appears around the pineapple. Type "elephant", and it goes looking for an elephant.

Traditional object detection doesn't work like that. You pick a fixed list of objects, collect lots of photos, draw boxes on them by hand, and train a model. If you want one new object later, you're often back to collecting photos again.

Zero-shot object detection changes that. Zero-shot means the model can look for something without us training it on our own examples. We give it a picture and a few words. It compares the words with parts of the picture, and tells us where it finds a match and how confident it is.

We'll use OWLv2, an open model from Google. And we'll run it on our own GPU, so there's no need to send photos to anyone else's service.

Why should you care? The same idea can help you sort a photo library, check a shelf in a shop, or give an AI agent a way to see what's in front of it. It won't always be right, and that's worth seeing too.

Let's practice hands on with a quick demo in KodeKloud Lab—your personal practice playground, where you learn by practicing and learn by doing, just like this.

## Closing

So that's object detection with nothing but words: one open model, a short Python script, and no training of our own.

If you'd like to go deeper, do check out our detailed AI courses on KodeKloud, where you can practise these topics with hands-on labs. Visit kodekloud.com to explore the courses and start learning by doing.

Now tell me in the comment box: what's the first thing you'd ask it to find? Your keys, your charger, or that one missing sock?

Thanks for watching, and I'll see you in the next video.
