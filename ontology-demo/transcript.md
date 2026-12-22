# Studio transcript: Direct LLM vs. ontology-powered LLM

## Opening

If you ask an AI model a simple business question about your own data, like "what's our Electronics revenue?", will it get the number right?

Most of the time, the model can read your tables. What it can't read is what your data means to your business. Your database might not have a category called Electronics at all. It might store laptops, phones, and headphones separately. And when your finance team says revenue, they probably don't count cancelled or refunded orders. None of that is written in the schema.

That missing meaning is what an ontology gives you. In plain English, an ontology is a short description of the concepts your business uses, like Electronics or Revenue, and how each one maps onto your actual data. It's knowledge your team carries around in their heads, written down in a way a machine can use.

In this video, we'll keep it really small. I've got a tiny SQLite orders database and a local LLM running on a single Tesla T4 GPU. We'll ask the same question twice. First, the direct LLM only sees the table schema. Then, the ontology-powered LLM sees the schema plus a short ontology file. Both will write SQL, we'll run it, and we'll compare their numbers with the correct answer.

It's one small Python script, one YAML file, and everything runs locally. Let's jump into the demo.

## Closing

That's the difference between a direct LLM and an ontology-powered LLM. With the same model and the same data, a short ontology told it what Electronics and Revenue actually mean, and that turned a wrong number into the right one.

If you'd like to go deeper, do check out our detailed AI and data courses on KodeKloud, where you can practise these topics with hands-on labs. Visit **kodekloud.com** to explore the courses and start learning by doing.

Thanks for watching, and I'll see you in the next video.
