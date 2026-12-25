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