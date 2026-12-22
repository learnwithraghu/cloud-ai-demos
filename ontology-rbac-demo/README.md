# Role-Based Access Control for AI Using an Ontology (Tesla T4 Demo)

**YouTube title (main):** Stop Your AI From Leaking Data: Role-Based Rules in an Ontology (Live Demo)

**Alternate titles:**
- How to Block AI Access by Role Using a 15-Line Ontology
- Finance Gets the Answer, Support Gets Blocked — AI Access Control With an Ontology

A small local demo on a Tesla T4 showing how role rules (`can_access` / `cannot_access`) in an ontology control what an LLM is allowed to query.

## What this demo shows

The same question — **"What is our total Electronics revenue?"** — is asked twice:

- **As `support`** (`python demo.py --role support`, the default): the direct LLM still writes SQL and leaks the data, while the ontology-powered LLM returns `ACCESS DENIED: Only the finance role can view Revenue.`
- **As `finance`** (`python demo.py --role finance`): the ontology-powered LLM allows access and returns the exact revenue (`2870`).

## Files

- `setup_db.py`: creates `orders.db` with 5 products and 8 orders.
- `ontology.yaml`: defines `Electronics`, `Revenue`, and two roles (`finance` and `support`).
- `demo.py`: runs the side-by-side comparison for the chosen `--role`.
- `transcript.md`: 1–2 minute studio headshot opening + closing with KodeKloud CTA.

## Setup on a Tesla T4 machine

```bash
ollama pull qwen2.5-coder:7b

cd ontology-rbac-demo
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt

python setup_db.py

# 1. Support role -> blocked by ontology
python demo.py --role support

# 2. Finance role -> allowed by ontology
python demo.py --role finance
```

## Recording flow (5–7 min video)

1. **Headshot (1–2 min)**: read the Opening from `transcript.md` on camera.
2. **Show `ontology.yaml` (~1 min)**: point out `roles: finance` vs `support` with `cannot_access: [Revenue]`.
3. **Run `python demo.py --role support` (~1.5 min)**: show the direct LLM leaking SQL while the ontology-powered LLM blocks it.
4. **Run `python demo.py --role finance` (~1 min)**: show the exact same question succeeding for `finance`.
5. **Closing (~30 sec)**: read the Closing from `transcript.md` on camera.
