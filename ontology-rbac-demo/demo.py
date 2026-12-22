import argparse
import os
import re
import sqlite3
import sys
from pathlib import Path

import requests

OLLAMA_URL = os.getenv("OLLAMA_URL", "http://localhost:11434/api/generate")
MODEL = os.getenv("OLLAMA_MODEL", "qwen2.5-coder:7b")
DEFAULT_QUESTION = "What is our total Electronics revenue?"

SCHEMA = """
products(id, name, category)
orders(id, product_id, amount, status)
"""


def ask_llm(prompt: str) -> str:
    resp = requests.post(
        OLLAMA_URL,
        json={"model": MODEL, "prompt": prompt, "stream": False, "options": {"temperature": 0}},
        timeout=120,
    )
    resp.raise_for_status()
    return resp.json()["response"].strip()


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


def build_prompt(context: str, question: str, role: str | None = None) -> str:
    role_line = f"Current user role: {role}\n" if role else ""
    return (
        "You write SQLite queries. If the ontology rules deny access for the current role, "
        "return ONLY the ACCESS DENIED message and NO SQL. "
        "Otherwise return ONLY one SQL query in a ```sql block.\n\n"
        f"{role_line}{context}\n"
        f"Question: {question}"
    )


def show(title: str, response: str) -> None:
    print("\n" + "=" * 60)
    print(title)
    print("-" * 60)
    if response.upper().startswith("ACCESS DENIED"):
        print(response)
    else:
        sql = extract_sql(response)
        print(sql)
        print("-" * 60)
        print("Result:", run_sql(sql))


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("question", nargs="?", default=DEFAULT_QUESTION)
    parser.add_argument("--role", default="support", choices=["finance", "support"])
    args = parser.parse_args()

    if not Path("orders.db").exists():
        sys.exit("orders.db not found. Run: python setup_db.py")

    ontology = Path("ontology.yaml").read_text()
    print(f"Question: {args.question}\nRole: {args.role} | Model: {MODEL}")

    direct = ask_llm(build_prompt(f"Database schema:\n{SCHEMA}", args.question))
    show("[1] DIRECT LLM (no ontology, no role rules)", direct)

    onto = ask_llm(
        build_prompt(
            f"Database schema:\n{SCHEMA}\nBusiness ontology:\n{ontology}",
            args.question,
            role=args.role,
        )
    )
    show(f"[2] ONTOLOGY-POWERED LLM (role={args.role})", onto)


if __name__ == "__main__":
    main()
