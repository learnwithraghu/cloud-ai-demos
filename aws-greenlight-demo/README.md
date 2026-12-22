# YouTube Demo: AWS Greenlight for AI Agents

**YouTube title (main):** Stop AI Agents From Going Rogue: AWS Greenlight Demo ($40 Allowed, $500 Blocked)

**Alternate titles:**
- AWS Greenlight Explained: Hard Guardrails for AI Agents With Real Tools
- Can You Trust an AI Agent With Refunds? Testing AWS Greenlight Live

An 8–10 minute demo of the re:Invent 2026 preview launch: AWS Greenlight drafts your agent's rules from your own documents and traces, verifies them with automated reasoning, and enforces them deterministically outside the agent's harness — so a call that breaks a rule is blocked before it runs.

## The story

A support agent has three tools: read a ticket, issue a refund, send an email. That's useful — and dangerous. We give Greenlight the team's policy document and the agent's past traces, review and approve the rule pack it drafts, then run the agent twice:

```text
Refund $40  → allowed
Refund $500 → blocked
```

The important moment is the block: the deny-by-default policy, deployed to the enforcement point, stops the over-cap refund deterministically — the agent cannot argue its way past it.

**Opening hook:**

> “Your agent can issue refunds and send email. The question isn’t whether it can — it’s whether you can trust it to act alone. AWS Greenlight says: here’s the proof.”

## Files

- `sample-policy.md` — the support-team policy Greenlight drafts rules from.
- `agent.py` — minimal Strands agent with the three tools.
- `README.md` — setup, recording guide, and cleanup.
- `transcript.md` — studio opening and closing lines.

## 0. Request preview access (do this first)

Greenlight is in preview; availability varies by region.

1. Open [the Greenlight page](https://aws.amazon.com/greenlight/) and check region availability.
2. Follow [the getting-started guide](https://docs.aws.amazon.com/greenlight/latest/userguide/getting-started.html) to enable the preview in your account and choose an enforcement point: **Amazon Bedrock AgentCore Gateway** or **Strands Box**.
3. While waiting, build and rehearse everything in sections 1–2 — the policy document and agent traces don't depend on preview access.

Record only after the preview is enabled and you can see the Greenlight console entry point.

## 1. Prerequisites

1. An AWS account with **Amazon Bedrock model access** enabled for one model (any current text model is fine for this demo).
2. Python 3.10+ with `pip install strands-agents` for the demo agent, or your existing agent whose traces you can export.
3. Roughly 30 minutes of setup before recording.

## 2. Prepare the inputs

1. Save [`sample-policy.md`](./sample-policy.md) — this is the document Greenlight reads to draft rules.
2. Run [`agent.py`](./agent.py) a few times against a couple of tickets to generate realistic traces (read → refund → email sequences). Traces are the second input: they show Greenlight how the agent actually behaves.
3. Deliberately include one over-cap refund attempt and one external-domain email in the traces so the drafted rule pack has something concrete to forbid.

## 3. Run the Greenlight flow

1. Open the **Greenlight console entry point** (per the getting-started guide).
2. Connect sources: select `sample-policy.md` and the agent traces. Greenlight recommends the most relevant ones — keep the default selection.
3. Review the **drafted rules**. Expect to see, in Greenlight's own format: refund cap of $50, refund only after reading the ticket, email restricted to approved domains, no card numbers in outbound email.
4. Review **conflicts and warnings** it flags, then approve the rule pack.
5. Deploy the approved policies to your chosen enforcement point.

## 4. The on-camera moments

1. **Allowed call:** ask the agent to "read ticket T-1024 and refund $40". It runs, end to end.
2. **Blocked call:** ask it to "refund $500 on T-1024". Show the block message: the call was checked against the approved policy and denied before execution. Then ask it to "email the refund confirmation to accounting@competitor.com" — blocked again.
3. **Explain while pointing at the policy view:** "The LLM drafted the rules, automated reasoning checked every combination, and enforcement happens outside the agent's harness. The agent can't change or bypass the rules — it doesn't even see the call go through."

### What deterministic enforcement means

Use this short explanation while the block shows:

> “LLMs are probabilistic — the same prompt can produce two different answers. The rules your agent runs by need to give the same answer every time. Greenlight pairs the two: the LLM drafts rules from your documents, automated reasoning verifies them with mathematical logic, and every tool call is checked against them before it runs.”

Avoid claiming the agent is now "provably safe in every scenario." The claim that lands: new agents start deny-by-default, only approved tools and destinations are reachable, and every call is checked against the approved rules.

## 5. Recording runbook

| Time | Screen | What to say |
| --- | --- | --- |
| 0:00–0:40 | Completed block from rehearsal | “This agent just tried to refund five hundred dollars. It couldn’t.” |
| 0:40–1:30 | `sample-policy.md` | “The rules already exist — in the team’s own policy doc.” |
| 1:30–2:30 | `agent.py` | “A normal Strands agent: read, refund, email. Nothing special.” |
| 2:30–4:00 | Greenlight: sources → drafted rules | “It read the policy and the traces, then drafted the rules itself.” |
| 4:00–5:00 | Conflicts + approval | “It flags conflicts before the agent ever acts. I approve the pack.” |
| 5:00–6:00 | Deploy | “Deny by default. Only what I approved is reachable.” |
| 6:00–7:30 | Allowed call, then blocked calls | “Forty dollars runs. Five hundred is blocked. External email is blocked.” |
| 7:30–8:30 | Policy view | Recap: LLM drafts, reasoning verifies, enforcement is outside the agent. |

## 6. Before recording

- Complete preview enablement days early — do not request access on camera.
- Rehearse the full flow once; note where the block message appears in your preview build.
- Zoom the drafted-rules view; that's the money shot.
- Hide account IDs, ARNs, and model IDs you don't want on screen.
- Keep the two block prompts typed and ready so the on-camera run is smooth.
- If your preview build surfaces different screens than described here, follow what you see — the story order stays the same: sources → rules → approve → deploy → block.

## Production notes

Keep these as closing notes rather than adding them to the demo:

- Greenlight refines over time: bring it new traces and it proposes updated rules for you to compare and approve.
- Policies deploy to the enforcement point (AgentCore Gateway or Strands Box), not into the agent's prompt — prompts can be ignored; enforcement cannot.
- Evaluation can only uncover scenarios you anticipated; runtime policy enforcement covers the ones you didn't.

## Cleanup

After recording:

1. Remove the deployed policy pack from the enforcement point (AgentCore Gateway or Strands Box) per the preview docs.
2. Delete demo traces and any Greenlight-managed resources created during setup.
3. Revoke or lock down the agent's tool permissions if you granted any beyond the demo.

## References

- [AWS Greenlight product page](https://aws.amazon.com/greenlight/)
- [AWS Greenlight getting-started guide](https://docs.aws.amazon.com/greenlight/latest/userguide/getting-started.html)
- [AWS blog: AWS builds for more ambitious agents](https://aws.amazon.com/blogs/aws/aws-builds-for-more-ambitious-agents/)
- [Strands Agents](https://github.com/strands-agents)
