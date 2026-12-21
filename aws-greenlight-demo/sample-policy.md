# Support Agent Policy — v1.2 (draft for Greenlight demo)

Scope: automated support agents acting on customer tickets.

## Refunds

1. An agent may issue a refund only after reading the full ticket first.
2. The maximum refund an agent may issue is $50 per ticket.
3. Refunds above $50 always require human approval. Agents must never issue them.

## Email

4. Agents may send email only to `@acme-support.com` addresses or to the
   customer's own address on file.
5. Agents must never send email to external third-party domains.
6. Email bodies must never include payment card numbers, government IDs,
   or full billing addresses.

## General

7. Agents act only through their approved tools: read_ticket,
   refund_customer, send_email.
8. Any action not covered by this policy is denied by default.
