# Studio transcript: Role-based access control for AI with an ontology

## Opening

Connecting an AI to your company's database feels like magic—until a support agent asks, "What's our total revenue?" and the AI happily hands over the number.

Right now, most LLMs wired up to a database act like a helpful intern with the master keys to every filing cabinet. Give them a schema and a question, and they'll write SQL for whoever asks. They have no idea who's standing in front of them, or which doors are supposed to be locked.

That's where role-based rules inside an ontology come in. Instead of only defining what concepts like Electronics and Revenue mean, your ontology also acts as the bouncer—spelling out which roles can ask for which metrics, and which ones get stopped at the door.

In this demo, I'm running a small SQLite orders database and a local LLM on a single Tesla T4 GPU. We'll ask the exact same Electronics revenue question twice. First, we'll run it as a support user—you'll see the direct LLM happily generate SQL and leak the number, while the ontology-powered LLM blocks it with an access denied message. Then we'll switch the role to finance, and watch the exact same question go through with the right answer.

It's one short YAML file, one Python demo script, and everything runs locally. Let's jump into the demo.

## Closing

That's how a few lines of role rules in an ontology turn an AI from an intern with master keys into a system that respects boundaries—blocking support while letting finance through on the exact same question.

If you'd like to go deeper, do check out our detailed AI and data courses on KodeKloud, where you can practise these topics with hands-on labs. Visit **kodekloud.com** to explore the courses and start learning by doing.

Thanks for watching, and I'll see you in the next video.
