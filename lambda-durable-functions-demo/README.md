# YouTube Demo: AWS Lambda Durable Functions

**YouTube title (main):** AWS Lambda Durable Functions Explained: Pause & Resume Without Repeating Work

**Alternate titles:**
- This AWS Lambda Pauses for 30 Seconds and Never Re-Runs Payments
- Stateful Workflows in AWS Lambda — No Step Functions, No Database

A 5–7 minute, console-only demo showing how a Lambda durable function can pause, resume, and preserve completed work without a database, queue, or external workflow service.

## The story

An order goes through this flow:

```text
Validate order → Take simulated payment → Wait 30 seconds → Confirm order
```

The important moment is after the wait: Lambda replays the handler, restores the completed step results from checkpoints, and continues with confirmation. The payment step does not run again after its result has been checkpointed.

**Opening hook:**

> “This Lambda workflow pauses for 30 seconds and resumes without repeating the payment step. Let’s build it using only the AWS console.”

## Files

- `index.mjs` — paste-ready Node.js durable function.
- `test-event.json` — test payload for the Lambda console.
- `transcript.md` — studio opening and closing lines.
- `README.md` — setup, recording guide, and cleanup.

No local npm install, deployment package, or AWS CLI commands are required for this demo. The Node.js Lambda runtime includes the Durable Execution SDK for development and testing.

## 1. Create the function

1. Open the **AWS Lambda console** in a region where durable functions are available.
2. Choose **Create Event Function**, then **Author from scratch**.
3. Enter:
   - **Function name:** `durable-order-demo`
   - **Runtime:** **Node.js 24**
4. Select **Enable durable execution**.
5. Keep the default option to create a new execution role. Lambda adds the permissions required for checkpoints and execution state.
6. Create the function, leaving the durable configuration at its defaults for this short demo.

## 2. Add the code

1. Open the function's **Code** tab.
2. Replace the contents of `index.mjs` with the contents of this folder's [`index.mjs`](./index.mjs).
3. Choose **Deploy**.

Point out only three ideas while showing the code:

- `withDurableExecution` turns the handler into a durable workflow.
- `context.step(...)` checkpoints business logic and its returned result.
- `context.wait(...)` suspends the workflow without consuming Lambda compute during the wait.

## 3. Run it

1. In the console's test-event section, create an event named `order-demo`.
2. Paste in [`test-event.json`](./test-event.json):

   ```json
   {
     "orderId": "order-demo-001",
     "amount": 49
   }
   ```

3. Save and run the test.
4. Open the function's **Durable executions** tab and select the new execution.
5. During the 30-second wait, show the completed steps and the pending wait. Refresh the execution until it reaches **Succeeded**.
6. Open the execution details and CloudWatch logs. Highlight:
   - The `validate-order`, `take-payment`, and `confirm-order` checkpoints.
   - The wait between payment and confirmation.
   - The saved payment result being used by the confirmation step.
   - The `PAYMENT EXECUTED` message appearing only once.

If the test view waits for the execution to finish, switch to **Durable executions** afterward; the completed timeline still shows the wait and checkpoints.

### Expected final result

```json
{
  "orderId": "order-demo-001",
  "status": "completed",
  "steps": [
    {
      "orderId": "order-demo-001",
      "status": "validated"
    },
    {
      "paymentId": "pay-order-demo-001",
      "status": "paid",
      "amount": 49
    },
    {
      "orderId": "order-demo-001",
      "status": "confirmed"
    }
  ]
}
```

## 4. Recording runbook

| Time | Screen | What to say |
| --- | --- | --- |
| 0:00–0:30 | A completed execution from rehearsal | “The workflow waited and resumed without repeating payment.” |
| 0:30–1:15 | Create-function screen | “This is a normal Lambda function with durable execution enabled.” |
| 1:15–2:30 | `index.mjs` | “Steps save progress; wait pauses the workflow.” |
| 2:30–3:00 | Test event | Start the order and open its durable execution. |
| 3:00–4:00 | Execution during the wait | Explain checkpoints, suspension, and replay. |
| 4:00–5:00 | Completed timeline and logs | Show the stored payment result and the single payment log. |
| Final 30 sec | Execution timeline | Recap: normal code, managed state, and no compute charge during waits. |

### What replay means

Use this short explanation while the wait is running:

> “A durable execution can span multiple Lambda invocations. After the wait, the handler runs again from the beginning, but completed steps return their checkpointed results instead of executing their business logic again. Execution then continues with the next incomplete operation.”

Avoid saying that all side effects are magically “exactly once.” Steps use at-least-once semantics around interruptions, so real payment or API calls still need idempotency keys.

## 5. Before recording

- Rehearse the complete flow once in the same AWS region.
- Confirm that all step names and the wait are visible in the execution timeline.
- Start the recorded run with a fresh function or a new order ID.
- Increase the browser zoom so code, operation names, and logs are readable.
- Keep the **Durable executions** tab ready while the wait runs.
- Hide account IDs, ARNs, or other information you do not want in the video.
- Do not change the function code during an active `$LATEST` execution.

## Production notes

Keep these as closing notes rather than adding them to the demo:

- Invoke published versions or aliases so running executions stay pinned to immutable code. The console's `$LATEST` shortcut is used here only for a disposable demo.
- Include the Durable Execution SDK in the deployment package for production rather than relying on the runtime-provided version.
- Make side-effecting steps idempotent and use durable execution versions carefully when changing workflow code.

## Cleanup

After recording:

1. Delete the `durable-order-demo` Lambda function.
2. Delete its CloudWatch log group: `/aws/lambda/durable-order-demo`.
3. Delete the console-created IAM execution role, usually named like `durable-order-demo-role-xxxxxxxx`.

## References

- [AWS Lambda: creating durable functions](https://docs.aws.amazon.com/lambda/latest/dg/durable-getting-started.html)
- [Durable Execution SDK quickstart](https://docs.aws.amazon.com/durable-execution/getting-started/quickstart/)
- [Durable execution steps and checkpointing](https://docs.aws.amazon.com/durable-execution/sdk-reference/operations/step/)
