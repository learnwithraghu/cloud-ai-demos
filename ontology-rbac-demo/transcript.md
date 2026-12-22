# Studio transcript: Role-based access control for AI with an ontology

## Opening

Once you connect an AI model to your company’s database, a new problem shows up immediately: who is allowed to ask what?

A finance analyst should be able to ask for total revenue. A support agent probably shouldn’t. If you just hand an LLM your database schema, it has no idea who is asking or which metrics are off limits. It will happily write SQL and return numbers that the user was never supposed to see.

That’s where role rules inside an ontology come in. Instead of only defining what concepts like Electronics and Revenue mean, your ontology can also define which roles can access which concepts—and which ones are blocked.

In this short demo, I’m running a small SQLite orders database and a local LLM on a single Tesla T4 GPU. We’ll ask the exact same revenue question twice. First, we’ll run it as a support user and watch the direct LLM happily generate SQL while the ontology-powered LLM blocks access. Then we’ll switch the role to finance and watch the exact same question succeed with the right number.

It’s one tiny YAML file, one small Python script, and everything runs locally. Let’s jump into the demo.

## Closing

That’s how a few lines of role rules in an ontology can stop an LLM from exposing restricted metrics—blocking support while letting finance through on the exact same question.

If you’d like to go deeper, do check out our detailed AI and data courses on KodeKloud, where you can practise these topics with hands-on labs. Visit **kodekloud.com** to explore the courses and start learning by doing.

Thanks for watching, and I’ll see you in the next video.
