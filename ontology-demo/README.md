# Ontology Explained in 5 Minutes (Local LLM Demo)

**YouTube title (main):** What Is an Ontology in AI? (Simple Demo With a Real Database)

**Alternate titles:**
- Why AI Needs an Ontology — Explained With One SQL Query
- Stop Guessing With Prompts: How an Ontology Fixes AI on Your Data

A small demo that asks a local LLM one business question about an orders database, twice:

1. **Direct LLM**: sees only the table schema.
2. **Ontology-powered LLM**: sees the schema **plus** `ontology.yaml`, a short file describing what the data means to the business.

Both write SQL, the SQL runs against SQLite, and we compare the numbers with the correct answer.

## Why the direct LLM gets it wrong

The question is: **"What is our total Electronics revenue?"**

The data contains two traps a schema alone can't explain:

- There is no `Electronics` category in the data. Products are stored as `Laptop`, `Phone`, and `Headphones`.
- "Revenue" only counts `shipped` and `delivered` orders. Cancelled and refunded orders don't count.

| Approach | Typical SQL | Result |
| --- | --- | --- |
| Direct LLM | `WHERE category = 'Electronics'` | `None` (no rows match) |
| Direct LLM (lucky guess on categories) | no status filter | `4120` (includes cancelled + refunded) |
| Ontology-powered LLM | category list + status filter from the ontology | `2870` |
| Correct answer | | `2870` |

LLM output varies between runs and models, so check your actual output before recording.

## Files

- `setup_db.py` creates `orders.db` with 5 products and 8 orders.
- `ontology.yaml` defines `Electronics`, `Apparel`, and `Revenue` in business terms and maps each one to the data.
- `1_without_ontology.py` asks the LLM with only the table schema (prints the prompt, SQL, and result).
- `2_with_ontology.py` injects `ontology.yaml` into the prompt and prints the full debug prompt, SQL, and result (`2870.0`).

## Setup on a Tesla T4 machine

```bash
ollama pull qwen2.5-coder:7b

cd ontology-demo
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt

python setup_db.py

# Step 1: Without ontology
python 1_without_ontology.py

# Step 2: With ontology (prints the updated prompt in debug mode)
python 2_with_ontology.py
```

To try another question, edit the `QUESTION` line at the top of either script (for example, `"What is our total Apparel revenue?"`).

The scripts use `qwen2.5-coder:7b`, which fits on a T4 and writes reliable SQL. To try another model, change the `"model"` value in the `requests.post` call.

## Recording flow (5 to 7 min video)

1. **Headshot (1 to 2 min)**: read the Opening from `transcript.md` on camera.
2. **Show the data (~1 min)**: open `setup_db.py`. Point out that categories are `Laptop`/`Phone`/`Headphones` and that some orders are `cancelled` or `refunded`.
3. **Show the ontology (~1 min)**: open `ontology.yaml`. Explain that it captures what `Electronics` and `Revenue` mean to the business.
4. **Run `python 1_without_ontology.py` (~1 min)**: show the prompt has only the schema, and the result is wrong (`None` or `4120`).
5. **Run `python 2_with_ontology.py` (~1.5 min)**: scroll through the debug prompt to show the ontology was added, then show the correct result (`2870`).
6. **Closing (~30 sec)**: read the Closing from `transcript.md` on camera.
