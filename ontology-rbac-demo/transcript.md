# Studio transcript: Role-based access control for AI with an ontology

## Opening

Connecting an AI to your company's database feels like magic—until a support agent asks, "What's our total revenue?" and the AI happily hands over the number.

Right now, most LLMs wired up to a database act like a helpful intern with the master keys to every filing cabinet. Give them a schema and a question, and they'll write SQL for whoever asks. They have no idea who's standing in front of them, or which doors are supposed to be locked.

Now, you can enforce role-based checks in many places—your application, an API gateway, or permissions in the database itself. But there's one place that's easy to overlook: the ontology. An ontology already defines what business concepts like Electronics and Revenue mean, and a well-designed one also thinks about who should see them. Right next to those definitions, it can spell out which roles can ask for which metrics, so the AI understands the rules along with the meaning.

As AI assistants get direct access to company data, that extra layer of awareness really pays off. Same question, two roles: support gets an access denied message, while finance gets the exact answer—all decided by one short YAML file.

Let's practice hands on with a quick demo in KodeKloud Lab—your personal practice playground, where you learn by practicing and learn by doing, just like this.

## Closing

That's how a few lines of role rules in an ontology add one more layer of protection, so the AI respects boundaries—blocking support while letting finance through on the exact same question.

If you'd like to go deeper, do check out our detailed AI and data courses on KodeKloud, where you can practise these topics with hands-on labs. Visit **kodekloud.com** to explore the courses and start learning by doing.

Let me know in the comment box: which role in your company should never get AI access to the numbers? And would you like a follow-up on row-level security for AI, where each user only sees their own data?

Thanks for watching, and I'll see you in the next video.
