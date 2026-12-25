# Studio transcript: I Hacked an AI's Brain With 20 Lines of Python

## Opening

What if you could change what an AI talks about, without training it and without touching your prompt?

Here's the idea. When a language model reads a word, it turns that word into a long list of numbers. Those numbers move through the model, layer by layer, and they shape what it says next. You can think of them as the model's thoughts.

And if thoughts are numbers, we can do math on them. Take the average numbers for sentences about pizza. Subtract the average for sentences about anything else. What's left is a direction that leans towards pizza. We call that a steering vector.

Why should you care? AI is being connected to real products and real systems. Prompts only work from the outside. Steering works on the inside, so it helps us understand what a model is doing, and how its behaviour can be changed.

The old way to change a model was to rewrite the prompt or train it again. Here, the prompt stays the same and the weights stay the same. We just add one vector while the model is answering.

Let's practice hands on with a quick demo in KodeKloud Lab—your personal practice playground, where you learn by practicing and learn by doing, just like this.

## Closing

So that's an AI steered from the inside, with a small open model, one steering vector and 20 lines of Python. No training, no prompt changes, no new weights.

If you'd like to go deeper, do check out our detailed AI courses on KodeKloud, where you can practise these topics with hands-on labs. Visit kodekloud.com to explore the courses and start learning by doing.

Now tell me in the comment box: if you could make an AI obsessed with one thing, what would it be? Cricket, coffee, or Kubernetes?

Thanks for watching, and I'll see you in the next video.
