# Studio transcript: Direct LLM vs. ontology-powered LLM

## Opening

Imagine hiring a brilliant analyst on their first day, handing them your database, and asking, "What's our Electronics revenue?" They can read every table and column, sure—but they have no idea how your business actually talks.

A database schema is like a street map with no labels. It shows you the roads, not which building is the bank. Your database might not even have a category called Electronics—it stores laptops, phones, and headphones separately. And when your finance team says revenue, they don't count cancelled or refunded orders. None of that lives in the schema.

That missing business dictionary is what an ontology gives you. In plain English, an ontology is a short file that spells out what your business terms—like Electronics or Revenue—actually mean, and how they map onto your tables. It's the tribal knowledge sitting in your team's heads, written down so an AI can use it.

In this video, we'll put that to the test with a tiny SQLite orders database and a local LLM running on a single Tesla T4 GPU. We'll run two short Python scripts on the exact same question. First, the direct LLM sees only the table schema and gets the number wrong. Then, the ontology-powered LLM gets the schema plus a short YAML ontology file, writes the right SQL, and lands on the exact answer.

Just two small Python scripts, one YAML file, and everything runs locally. Let's jump into the demo.

## Closing

That's the difference an ontology makes. Same model, same database—just a short YAML file giving the AI the business dictionary it was missing, turning a wrong guess into the exact number.

If you'd like to go deeper, do check out our detailed AI and data courses on KodeKloud, where you can practise these topics with hands-on labs. Visit **kodekloud.com** to explore the courses and start learning by doing.

Thanks for watching, and I'll see you in the next video.
