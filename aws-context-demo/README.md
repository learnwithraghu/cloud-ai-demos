# YouTube Demo: AWS Context — Shared Business Knowledge for Agents

**YouTube title (main):** AWS Context Explained: Give AI Agents Your Business Definitions (Live Demo)

**Alternate titles:**
- Why AI Agents Misread Your Database — And How AWS Context Fixes It
- AWS Context in 5 Minutes: Traceable Answers From Your Company's Data

A 5–7 minute, console-only demo of the re:Invent GA launch: AWS Context builds a governed context graph that maps your data, documents, and business rules — so agents answer with your definitions, not generic ones. Every answer traces back to its source.

## The story

AWS provides the sample for us: a small online store with customers, orders, products, payments, and shipments in the AWS Glue Data Catalog, plus a store policy and support chats in a Bedrock knowledge base. We create the sample context, explore what the graph built, and ask it a question a database alone can't answer:

```text
Create context with sample data → Explore entities → Chat with context
```

The important moment is the answer trail: "How many orders are still pending?" has no `pending` column — the meaning lives in a glossary term the graph tagged to the `orders` table. The answer shows the steps, the SQL it ran, and links every number to its source.

**Opening hook:**

> “Your agent can query your database. But does it know what ‘active customer’ means at your company? AWS Context says: here’s the graph that does.”

## Files

- `questions.md` — paste-ready prompts for the console chat.
- `README.md` — setup, recording guide, and cleanup.
- `transcript.md` — studio opening and closing lines.

No CLI, no agents to configure. The console's **Chat with context** uses the same retrieval API your agents call, so what you record is what an agent would receive.

## Prerequisites

1. A Region where AWS Context is available (check the user guide's region-availability page).
2. Permissions to create AWS Context resources, a Bedrock managed knowledge base, a Glue database, an S3 bucket, and IAM roles (admin or delegated setup works).
3. Fewer than 20 Agent Contexts in your account — the sample setup stops at the quota.

## 1. Create the sample Agent Context

1. Open the **AWS Context console** (`console.aws.amazon.com/context/`).
2. On the **Overview** page, under **Quick create**, choose **Create context with sample data**.
3. AWS Context sets everything up: sample tables and documents, two connections, and the Agent Context `agent-context-sample`. Setup takes a few minutes; wait for status **Active** and the message **Data ingestion is complete**.
4. Point out the **Connections** tab while it finishes:
   - `agent-context-sample-data-catalog` — the Glue Data Catalog connection, using the built-in **Data** ontology.
   - `agent-context-sample-managed-knowledgebase` — the Bedrock knowledge base connection, using **Enterprise** and **Business Process** ontologies to extract entities from documents.

## 2. Explore the entities

1. Open the **Entities** tab. The list shows tables, columns, glossary terms such as **Pending order**, and documents from the knowledge base.
2. Search for `orders`, and open the `orders` entity of type **Table**.
3. In its details, show:
   - **Ontology** — the built-in Data ontology AWS Context applied.
   - **Source** — the actual Glue table, not a copy of the data.
   - **Relationships** — links to its columns (`HAS_COLUMN`) and glossary terms (`TAGGED_WITH`).
4. Click through one relationship to a glossary term. This is the money shot: the business vocabulary lives in the graph, attached to the tables it applies to.

### What a context graph means

Use this short explanation while exploring:

> “AWS Context doesn’t move your data out of its source systems. It indexes metadata and documents and builds the graph from them — and when an answer needs the data itself, it queries the source directly. Every request is scoped to the caller’s permissions, so an agent only sees what its user is allowed to see.”

Avoid claiming the graph "knows everything." The precise claim: it maps what the terms mean, how numbers are calculated, and which rules apply — and experts can correct what it infers.

## 3. Chat with context (the wow moment)

1. On the `agent-context-sample` page, choose **Chat with context**.
2. Enable **Details** so the answer trail is visible.
3. Paste the first question from [`questions.md`](./questions.md):

   > How many orders are still pending, and what are they worth in total?

4. After roughly 20 seconds, the answer appears: **423 pending orders worth $727,580.50** (per the AWS docs' expected result — exact numbers may shift if the sample changes).
5. Walk the trail:
   - The **steps** list what it searched, which tables it found, and the SQL it ran.
   - Each number links to its **source** — a query result, a column, or a glossary term.
   - **Trace details** shows every event with timings; **JSON** shows the raw events.
6. Ask a second, cross-table question: *How many customers have never placed an order?* — again, walk the steps briefly.

## 4. Documents in the graph (brief)

Point back at the Entities list: document entities extracted from the store policy and support chats are in the same graph as the tables. One line: "Structured tables, business documents, and glossary terms — one graph, one governed layer." Keep this moment short; the trail in step 3 is the star.

## 5. Recording runbook

| Time | Screen | What to say |
| --- | --- | --- |
| 0:00–0:30 | Completed answer from rehearsal | “No column called ‘pending’ — but the agent knew. Watch how.” |
| 0:30–1:15 | Overview → Quick create | “AWS builds the sample for us: tables, documents, connections, graph.” |
| 1:15–2:00 | Connections tab | “Two connections: the data catalog and the knowledge base. Ontologies do the mapping.” |
| 2:00–3:00 | Entities tab | “Tables, columns, glossary terms, documents — one graph. And this is metadata, not a data copy.” |
| 3:00–4:00 | `orders` entity + relationships | “‘Pending order’ is a glossary term, tagged onto the table. That’s business vocabulary.” |
| 4:00–5:30 | Chat with context, Details on | Ask the pending-orders question; walk steps, SQL, sources, trace. |
| 5:30–6:30 | Second question | “Cross-table question, same trace. Every number links back.” |
| Final 30 sec | Answer + sources | Recap: governed graph, traceable answers, agent-ready over MCP. |

## 6. Before recording

- Rehearse once end-to-end; sample setup takes a few minutes, so pre-build the context and cut the wait, or record the wait off-camera.
- Confirm the console shows **Chat with context** and the **Evaluation** tab in your region's build; follow what you see if screens differ.
- Zoom the steps-and-sources panel — that's the money shot.
- Hide account IDs and ARNs you don't want on screen.
- Keep `questions.md` open for quick pasting.

## Production notes

Keep these as closing notes rather than adding them to the demo:

- Agents reach the graph over MCP and APIs — Bedrock AgentCore, AWS Quick, Claude Code, Kiro, or any MCP-compatible client — with no integration work per agent. That's the follow-up video.
- The graph improves with use: agent feedback and expert corrections go through curation policies before any agent uses them.
- With your own data, connect Aurora, RDS, DynamoDB, Redshift, Athena, or S3 sources; graph creation and storage from AWS structured data services are free.

## Cost notes (state honestly on camera)

- **Free:** context graph creation and storage from supported AWS structured data services.
- **Trial:** 3,750 agent units, one-time in your first 30 days — covers console chats like this demo (roughly 2,700 retrieval calls' worth).
- **Not free:** the sample creates real resources — a Bedrock knowledge base, S3 bucket, Glue database, and IAM roles — that you pay for until you delete them. Record, then clean up promptly.
- After the trial, agentic operations cost $0.04 per agent-unit.

## Cleanup

1. Open the **AWS Context console** → **Agent context** in the navigation pane.
2. Select `agent-context-sample`, choose **Delete**, and confirm.

## References

- [AWS Context product page](https://aws.amazon.com/data/context/)
- [AWS Context pricing](https://aws.amazon.com/data/context/pricing/)
- [Getting started with AWS Context (sample tutorials)](https://docs.aws.amazon.com/context/latest/userguide/getting-started.md)
- [AWS blog: AWS helps agents do more with your data](https://aws.amazon.com/blogs/aws/aws-helps-agents-do-more-with-your-data/)
