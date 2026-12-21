# Video idea backlog — re:Invent 2026

Verified against the AWS News Blog (Dec 2026). Ranked by fit with the channel format: console-only, one wow moment, 5–7 minutes, tried out for free. Each idea becomes a folder following the `lambda-durable-functions-demo` pattern (README + paste-ready assets + transcript via the youtube-transcript skill).

## Ready to build (low hassle)

| Idea | Hook | Category | Cost | Notes |
| --- | --- | --- | --- | --- |
| **AWS Ops Agent for FinOps (preview)** | "I asked AWS why my bill went up — it answered" | AI + DevOps | Free in preview | Ask natural-language cost questions over Organizations data in Billing and Cost Management Data Hub. Needs some seeded spend; pair with free-tier services. |
| **Lambda Web Functions** | "I ran my chatbot on Lambda without changing a line — one command → live URL" | AI + DevOps | Free tier (Bedrock pennies) | **CLI-format video** (`aws lambda-web deploy`). Pairs a Web Function with a Bedrock chat endpoint; stateless client-sent history. Deploy is CLI-first, so not console-only. Static-site variant ("host a website, no container") works too. |
| **Lambda 30-minute timeout** | "Lambda's limit doubled again — one function, 30 minutes" | DevOps | Free tier | Doubled from 15 min (first change since 2018). Pairs naturally with the durable-functions video. |
| **AWS Emulator** | "Run Lambda and S3 locally — zero AWS account" | DevOps | Free, local | From the same developer-launch batch; strong for the local-dev audience. |
| **Aurora PostgreSQL ↔ S3 Tables (preview)** | "Operational data in the lake in minutes — no ETL" | Data + DevOps | Free tier (Aurora) | Preview; Iceberg tables land in S3, queryable by Athena/EMR/Redshift. More setup than Athena demo. |

## Worth doing, not free

| Idea | Hook | Cost caveat |
| --- | --- | --- |
| **Amazon Ergo on Bedrock** | "AWS brought the DuckDB team's frontier model to Bedrock" | Per-token; a small agentic demo is pennies. Frame as "cheap, not free". |
| **Lambda GPU (Managed Instances)** | "Serverless GPU inference — no EC2 to manage" | EC2 GPU pricing + management fee. Short demo still costs a few dollars. |

## Built

- [x] Lambda durable functions (`lambda-durable-functions-demo/`)
- [x] Athena powered by DuckDB (`athena-duckdb-demo/`)
- [x] AI chatbot on Lambda + Function URL (`lambda-chatbot-demo/`) — console-only chatbot, request/response via Bedrock Converse
- [x] AWS Context (`aws-context-demo/`) — console-only, sample store context graph, chat with traceable answers
- [ ] AWS Greenlight (`aws-greenlight-demo/`) — built, awaiting preview access (Step 0 in its README)
