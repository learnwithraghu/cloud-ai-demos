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

# 2. Two prompts for the same question: without and with the ontology + role
prompts = {
    "[1] DIRECT LLM (no ontology, no role rules)": f"""You write SQLite queries. Return ONLY one SQL query in a ```sql block.

Database schema:
{SCHEMA}
Question: {QUESTION}""",
    f"[2] ONTOLOGY-POWERED LLM (role={ROLE})": f"""You write SQLite queries.
Check the rules under `roles.{ROLE}` ONLY (ignore other roles).
- If `roles.{ROLE}` has `cannot_access` for what is asked, return ONLY its ACCESS DENIED message and NO SQL.
- If `roles.{ROLE}` has `can_access` for what is asked, return ONLY one SQL query in a ```sql block.

Current user role: {ROLE}
Database schema:
{SCHEMA}
Business ontology:
{ontology}
Question: {QUESTION}""",
}

print(f"Question: {QUESTION}\nRole: {ROLE}")

for title, prompt in prompts.items():
    # 3. Ask the local LLM running on the T4
    response = requests.post(
        "http://localhost:11434/api/generate",
        json={"model": "qwen2.5-coder:7b", "prompt": prompt, "stream": False, "options": {"temperature": 0}},
    ).json()["response"].strip()

    print("\n" + "=" * 60)
    print(title)
    print("-" * 60)

    # 4. Blocked by the ontology? Show the message and stop here
    if response.upper().startswith("ACCESS DENIED"):
        print(response)
        continue

    # 5. Otherwise pull the SQL out of the ```sql block and run it
    match = re.search(r"```(?:sql)?\s*(.*?)```", response, re.DOTALL)
    sql = (match.group(1) if match else response).strip()
    print(sql)
    print("-" * 60)
    try:
        print("Result:", sqlite3.connect("orders.db").execute(sql).fetchall())
    except sqlite3.Error as err:
        print("SQL error:", err)
