import os
import re
import sqlite3
import sys
from pathlib import Path

import requests

OLLAMA_URL = os.getenv("OLLAMA_URL", "http://localhost:11434/api/generate")
MODEL = os.getenv("OLLAMA_MODEL", "qwen2.5-coder:7b")

QUESTION = sys.argv[1] if len(sys.argv) > 1 else "What is our total Electronics revenue?"

SCHEMA = """
products(id, name, category)
orders(id, product_id, amount, status)
"""

CORRECT_SQL = """
SELECT SUM(o.amount) FROM orders o JOIN products p ON o.product_id = p.id
WHERE p.category IN ('Laptop', 'Phone', 'Headphones')
  AND o.status IN ('shipped', 'delivered')
"""


def ask_llm(prompt: str) -> str:
    resp = requests.post(
        OLLAMA_URL,
        json={"model": MODEL, "prompt": prompt, "stream": False, "options": {"temperature": 0}},
        timeout=120,
    )
    resp.raise_for_status()
    return resp.json()["response"]


def extract_sql(text: str) -> str:
    block = re.search(r"```(?:sql)?\s*(.*?)```", text, re.DOTALL | re.IGNORECASE)
    sql = block.group(1) if block else text
    return sql.strip().rstrip(";")


def run_sql(sql: str):
    with sqlite3.connect("orders.db") as conn:
        try:
            return conn.execute(sql).fetchall()
        except sqlite3.Error as exc:
            return f"SQL error: {exc}"


def build_prompt(context: str) -> str:
    return (
        "You write SQLite queries. Return ONLY one SQL query in a ```sql block.\n\n"
        f"{context}\n"
        f"Question: {QUESTION}"
    )


def show(title: str, sql: str) -> None:
    print("\n" + "=" * 60)
    print(title)
    print("-" * 60)
    print(sql)
    print("-" * 60)
    print("Result:", run_sql(sql))


def main() -> None:
    if not Path("orders.db").exists():
        sys.exit("orders.db not found. Run: python setup_db.py")

    ontology = Path("ontology.yaml").read_text()
    print(f"Question: {QUESTION}\nModel: {MODEL}")

    direct_sql = extract_sql(ask_llm(build_prompt(f"Database schema:\n{SCHEMA}")))
    show("[1] DIRECT LLM (schema only)", direct_sql)

    onto_sql = extract_sql(
        ask_llm(build_prompt(f"Database schema:\n{SCHEMA}\nBusiness ontology:\n{ontology}"))
    )
    show("[2] ONTOLOGY-POWERED LLM (schema + ontology.yaml)", onto_sql)

    if len(sys.argv) == 1:
        show("[3] CORRECT ANSWER", CORRECT_SQL.strip())


if __name__ == "__main__":
    main()
