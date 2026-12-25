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

## Proposed for review (not built or test-run yet)

Listed in suggested build order. Format: 1–2 min headshot, 5–7 min demo, closing, under 10 min total.

### 1. I Hacked an AI's Brain With 20 Lines of Python (No Training, No Prompt)

- **Status:** Code in `activation-steering-demo/`, not yet run
- **Runs on:** Tesla T4
- **Demo:** Ask a small Qwen model a normal question, then add a "steering vector" inside one layer. It now drags every answer back to pizza. Turn the strength up until it breaks.
- **Why it's fresh:** Students know prompting and fine-tuning; few have seen activation steering.
- **Risk:** The right layer and strength need tuning before recording.

### 2. This AI Doesn't Write Left to Right

- **Runs on:** Tesla T4
- **Demo:** A normal LLM types word by word; a diffusion LLM starts with all blanks and fills them in any order, live in the terminal.
- **Why it's fresh:** It applies the image-generator idea to text. Candidate: the Qwen3-0.6B diffusion checkpoint from [dLLM](https://huggingface.co/papers/2602.22661).
- **Risk:** A model this small gives weak answers, so show how it writes, not quality or speed.

### 3. I Let AI Run `rm -rf /` on AWS. Here's What Happened

- **Runs on:** AWS (Lambda MicroVMs)
- **Demo:** Run destructive "AI-written" code in one MicroVM, show a second one untouched, then suspend and resume it with its state intact.
- **Why it's fresh:** [Lambda MicroVMs](https://aws.amazon.com/blogs/aws/run-isolated-sandboxes-with-full-lifecycle-control-aws-lambda-introduces-microvms/) launched in June 2026.
- **Risk:** Usage is billed; confirm region and current rates first. Build the image before recording.

### 4. This Resume Hacked the AI Recruiter

- **Runs on:** Tesla T4
- **Demo:** Two PDFs look identical, but one hides white text. The weak candidate jumps to the top score; add a defense and the score drops back.
- **Why it's fresh:** It makes prompt injection personal. A [study](https://pratt.duke.edu/news/thwarting-prompt-injection/) found hidden instructions in about 1% of 200,000 resumes.
- **Risk:** The attack must work reliably on the chosen model. Use fictional candidates only.

### 5. I Gave My AI Agent a Wallet and a $1 Limit

- **Runs on:** AWS (Bedrock AgentCore)
- **Demo:** An agent pays for a paid API by itself with test money, then tries to overspend and gets blocked.
- **Why it's fresh:** [AgentCore payments](https://aws.amazon.com/about-aws/whats-new/2026/08/bedrock-agentcore-payments-ga/) became generally available in August 2026.
- **Risk:** Hardest setup (wallet provider account plus testnet funds). Do setup off camera.
