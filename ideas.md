# YouTube video ideas

Technical video ideas for the channel. Ranked by fit with the channel format: concise setup, one wow moment, 5–7 minutes, with a 1–2 minute studio headshot opening before jumping into the demo. Each idea becomes a folder following the `lambda-web-functions-demo` / `ontology-demo` pattern (README + paste-ready assets + transcript via the `youtube-transcript` skill).

## Ready to build (low hassle)

| Idea | Hook | Category | Cost | Notes |
| --- | --- | --- | --- | --- |
| **AWS Ops Agent for FinOps (preview)** | "I asked AWS why my bill went up — it answered" | AI + DevOps | Free in preview | Ask natural-language cost questions over Organizations data in Billing and Cost Management Data Hub. Needs some seeded spend; pair with free-tier services. |
| **Lambda 30-minute timeout** | "Lambda's limit doubled again — one function, 30 minutes" | DevOps | Free tier | Doubled from 15 min (first change since 2018). Pairs naturally with the Web Functions video. |
| **AWS Emulator** | "Run Lambda and S3 locally — zero AWS account" | DevOps | Free, local | From the same developer-launch batch; strong for the local-dev audience. |
| **Aurora PostgreSQL ↔ S3 Tables (preview)** | "Operational data in the lake in minutes — no ETL" | Data + DevOps | Free tier (Aurora) | Preview; Iceberg tables land in S3, queryable by Athena/EMR/Redshift. More setup than Athena demo. |

## Worth doing, not free

| Idea | Hook | Cost caveat |
| --- | --- | --- |
| **Amazon Ergo on Bedrock** | "AWS brought the DuckDB team's frontier model to Bedrock" | Per-token; a small agentic demo is pennies. Frame as "cheap, not free". |
| **Lambda GPU (Managed Instances)** | "Serverless GPU inference — no EC2 to manage" | EC2 GPU pricing + management fee. Short demo still costs a few dollars. |

## Built

- [x] Lambda Durable Functions (`lambda-durable-functions-demo/`) — plain Python multi-step order workflow using `aws-durable-execution-sdk-python` with `@durable_execution`, `@durable_step`, `context.wait()`, and automatic checkpoint/replay
- [x] Lambda Web Functions (`lambda-web-functions-demo/`) — plain Python Flask app on a Web Function (Python 3.15 preview) with a built-in HTTPS endpoint; no handler, API Gateway, or adapter
- [x] AWS Context (`aws-context-demo/`) — console-only, sample store context graph, chat with traceable answers
- [x] Ontology explained with a local LLM (`ontology-demo/`) — Tesla T4 local demo over a SQLite orders database, comparing a direct LLM's SQL answer with an ontology-powered LLM's answer
- [x] Ontology role-based access control (`ontology-rbac-demo/`) — Tesla T4 local demo showing `can_access` / `cannot_access` role rules (`support` blocked, `finance` allowed)

## Picked (code written, not run yet)

| Idea | Folder | Runs on |
| --- | --- | --- |
| I Hacked an AI's Brain With 20 Lines of Python (No Training, No Prompt) | `activation-steering-demo/` | Tesla T4 |
| I Let AI Run `rm -rf /` on AWS. Here's What Happened | `lambda-microvm-demo/` | AWS Lambda MicroVMs |

## New for review: data engineering (not built)

Listed in suggested build order. All can start on one machine with open-source tools.

### 1. My Data Lives Once. Two Engines Query It (Apache Polaris + DuckDB)

- **Demo:** Start Polaris in Docker, write an Iceberg table with PyIceberg, then query and append to it from DuckDB. Both see the same rows, with no copy.
- **Why it's fresh:** Students know databases; few have seen a shared open catalog. DuckDB documents [attaching Polaris](https://duckdb.org/docs/lts/core_extensions/iceberg/iceberg_rest_catalogs).
- **Risk:** Catalog credentials and storage setup are fiddly. Do them off camera.

### 2. I Turned DuckDB Into a Database Server

- **Demo:** Two terminals write to one DuckDB at the same time over the Quack protocol.
- **Why it's fresh:** DuckDB is known as a single-process, in-app database. See [Quack](https://duckdb.org/2026/05/12/quack-remote-protocol) and [DuckDB 2.0](https://duckdb.org/2026/10/21/announcing-duckdb-200).
- **Risk:** Quack is new, so pin the DuckDB version.

### 3. 1,000 Tiny Inserts: The Data Lake Problem Nobody Shows You

- **Demo:** Insert rows one at a time into Iceberg and count the files piling up. Do the same in DuckLake, which can keep small writes in its catalog database.
- **Why it's fresh:** The small-files problem becomes something you can watch.
- **Risk:** Check DuckLake's current data inlining defaults before claiming a result.

### 4. Stop Storing JSON as Text

- **Demo:** Run the same query over the same events stored as JSON and as DuckDB's VARIANT type, and compare time and size.
- **Why it's fresh:** VARIANT is part of [DuckDB 2.0](https://duckdb.org/2026/10/21/announcing-duckdb-200).
- **Risk:** The speed gap depends on the data. Measure before choosing a title number.

### 5. My AI Agent Found the Right Table by Itself

- **Demo:** A local model on the T4 reads table names and descriptions from Polaris, picks a table, writes SQL, and DuckDB runs it.
- **Why it's fresh:** It connects your ontology videos to the lakehouse.
- **Risk:** Model output varies; keep the catalog small.

## New for review: Hugging Face (not built)

Simple demos: one idea, a few lines, a result you can see. All run on the Tesla T4.

### 1. Run a Hugging Face Model With One Command

- **Demo:** Pick a model on Hugging Face and run it with `ollama run hf.co/<user>/<model>`.
- **Student takeaway:** How to try a new model in a minute.

### 2. Find Anything in a Photo Just by Typing Its Name

- **Status:** Code in `find-anything-demo/`, not yet run
- **Demo:** Type "red cup" or "helmet", and the model draws a box around it.
- **Student takeaway:** Object detection without training.

### 3. Ask Questions About Any Screenshot

- **Demo:** Give a small vision model an error screenshot or a bill and ask what it says.
- **Student takeaway:** Models can read images, not only text.

### 4. Build a Web App for Your AI in 10 Lines

- **Demo:** Wrap a model in Gradio and open it in the browser.
- **Student takeaway:** Turn a script into something others can use.

### 5. Type a Sentence, Get a Picture on Your Own GPU

- **Demo:** Generate images locally with a small, fast image model and change the prompt live.
- **Student takeaway:** How text-to-image works in practice.

## Parked (AI ideas not picked yet)

- **This AI Doesn't Write Left to Right** (T4): watch a diffusion language model fill in blanks in any order.
- **This Resume Hacked the AI Recruiter** (T4): hidden text in a PDF changes the score, then a defense.
- **I Gave My AI Agent a Wallet and a $1 Limit** (AWS): AgentCore payments with a spending cap.
