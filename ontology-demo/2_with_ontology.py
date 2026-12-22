import re
import sqlite3

import requests

QUESTION = "What is our total Electronics revenue?"

SCHEMA = """
products(id, name, category)
orders(id, product_id, amount, status)
"""

# 1. Load the ontology: what our data means to the business
ontology = open("ontology.yaml").read()

# 2. Build the prompt: schema + ONTOLOGY + question
prompt = f"""You write SQLite queries. Return ONLY one SQL query in a ```sql block.

Database schema:
{SCHEMA}
Business ontology:
{ontology}
Question: {QUESTION}
"""

print("=== DEBUG: PROMPT SENT TO LLM (WITH ONTOLOGY) ===")
print(prompt)

# 3. Ask the same local LLM running on the T4
response = requests.post(
    "http://localhost:11434/api/generate",
    json={"model": "qwen2.5-coder:7b", "prompt": prompt, "stream": False, "options": {"temperature": 0}},
).json()["response"]

# 4. Pull the SQL out of the ```sql block
match = re.search(r"```(?:sql)?\s*(.*?)```", response, re.DOTALL)
sql = match.group(1) if match else response

print("=== SQL GENERATED ===")
print(sql)

# 5. Run the SQL against our orders database
db = sqlite3.connect("orders.db")
print("=== RESULT ===")
print(db.execute(sql).fetchall())
