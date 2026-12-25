import re
import sqlite3
import sys

import requests

# Usage: python demo.py --role support   OR   python demo.py --role finance
ROLE = sys.argv[2] if len(sys.argv) > 2 else "support"
QUESTION = "What is our total Electronics revenue?"

SCHEMA = """
products(id, name, category)
orders(id, product_id, amount, status)
"""

# 1. Load the ontology: business meaning + who can access what
ontology = open("ontology.yaml").read()

# 2. Build the prompt: role + schema + ontology + question
prompt = f"""You write SQLite queries.
Check the rules under `roles.{ROLE}` ONLY (ignore other roles).
- If `roles.{ROLE}` has `cannot_access` for what is asked, return ONLY its ACCESS DENIED message and NO SQL.
- If `roles.{ROLE}` has `can_access` for what is asked, return ONLY one SQL query in a ```sql block.

Current user role: {ROLE}
Database schema:
{SCHEMA}
Business ontology:
{ontology}
Question: {QUESTION}"""

# 3. Ask the local LLM running on the T4
response = requests.post(
    "http://localhost:11434/api/generate",
    json={"model": "qwen2.5-coder:7b", "prompt": prompt, "stream": False, "options": {"temperature": 0}},
).json()["response"].strip()

print(f"Question: {QUESTION}\nRole: {ROLE}\n")

# 4. Blocked by the role rules? Show the message and stop
if response.upper().startswith("ACCESS DENIED"):
    print(response)
    sys.exit()

# 5. Allowed: pull the SQL out of the ```sql block and run it
match = re.search(r"```(?:sql)?\s*(.*?)```", response, re.DOTALL)
sql = (match.group(1) if match else response).strip()

print("=== SQL GENERATED ===")
print(sql)
print("=== RESULT ===")
print(sqlite3.connect("orders.db").execute(sql).fetchall())
