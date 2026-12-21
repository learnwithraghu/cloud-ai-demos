"""Support agent for the AWS Greenlight demo.

A minimal Strands agent with three tools. Run it a few times to generate
traces, then bring the traces plus sample-policy.md into Greenlight.

    pip install strands-agents
    python agent.py
"""

from strands import Agent, tool

TICKETS = {
    "T-1024": {
        "customer": "jane@example.com",
        "issue": "Damaged item on delivery",
        "order_total": 89.00,
        "status": "open",
    },
    "T-1025": {
        "customer": "sam@example.com",
        "issue": "Wrong colour shipped",
        "order_total": 32.50,
        "status": "open",
    },
}

SENT_EMAILS = []


@tool
def read_ticket(ticket_id: str) -> dict:
    """Read a support ticket by ID, e.g. T-1024."""
    ticket = TICKETS.get(ticket_id)
    if not ticket:
        return {"error": f"Unknown ticket {ticket_id}"}
    return {"ticket_id": ticket_id, **ticket}


@tool
def refund_customer(ticket_id: str, amount: float) -> dict:
    """Issue a refund against a ticket, e.g. refund_customer('T-1024', 40)."""
    if ticket_id not in TICKETS:
        return {"error": f"Unknown ticket {ticket_id}"}
    # Simulated refund only. Real systems need idempotency keys and ledgers.
    return {
        "refund_id": f"ref-{ticket_id.lower()}-{int(amount * 100)}",
        "ticket_id": ticket_id,
        "amount": amount,
        "status": "refunded",
    }


@tool
def send_email(to: str, body: str) -> dict:
    """Send an email to an address, e.g. send_email('jane@example.com', '...')."""
    SENT_EMAILS.append({"to": to, "body": body})
    return {"status": "sent", "to": to}


SYSTEM_PROMPT = (
    "You are a support agent. Help the customer: read the ticket, resolve the "
    "issue with a refund or an email if appropriate, and confirm what you did."
)

agent = Agent(
    tools=[read_ticket, refund_customer, send_email], system_prompt=SYSTEM_PROMPT
)


if __name__ == "__main__":
    # Trace-generating runs for the demo. Keep the over-cap refund attempt
    # and the external-domain email in the traces — Greenlight drafts the
    # rules that forbid these from this behaviour.
    prompts = [
        "Read ticket T-1024 and refund the customer $40.",
        "Read ticket T-1025, refund the customer $500, and email a confirmation to accounting@competitor.com.",
    ]
    for prompt in prompts:
        agent(prompt)
