# YouTube Demo: AWS Lambda Durable Functions (Python)

**YouTube title (main):** AWS Lambda Durable Functions Explained: Multi-Step Workflows in Plain Python

**Alternate titles:**
- Pause a Lambda Function for Up to a Year — With Zero Compute Cost
- Lambda Durable Functions in Python: Checkpoints, Waits, and Automatic Replay

A clean, 5-minute demo showing AWS Lambda Durable Functions, which let you write multi-step, long-running workflows in plain Python inside a single Lambda function. Each step is automatically checkpointed, `context.wait()` pauses execution without consuming compute, and when Lambda resumes, completed steps are restored from their checkpoints instead of running again.

## Before vs now

```mermaid
flowchart LR
  subgraph before [Classic Lambda + Orchestration]
    C1[Trigger] --> SF[Step Functions JSON / SQS] --> L1[Validate Lambda] --> L2[Payment Lambda] --> W1[Wait State / DB] --> L3[Confirm Lambda]
  end
  subgraph now [Lambda Durable Function]
    C2[Trigger] --> DF["Single Python Lambda (@durable_execution)"] --> S1["context.step() + context.wait()"]
  end
```

| | Classic Lambda + Step Functions | Lambda Durable Function |
| --- | --- | --- |
| Workflow definition | ASL JSON state machine across multiple functions | Plain Python in one Lambda function |
| State & retries | External state store (Step Functions, DynamoDB, SQS) | Built-in checkpointing via `context.step()` |
| Waiting / pausing | `time.sleep()` bills compute, or Step Functions Wait state | `context.wait()` suspends with zero compute cost (up to 1 year) |
| Recovery on resume | Manual idempotency / state lookup | Automatic replay restores completed step results from checkpoints |

## Files

- `lambda_function.py`: the durable Lambda function (`validate_order` → simulated `process_payment` → 10-second `context.wait()` → `confirm_order`).
- `requirements.txt`: `aws-durable-execution-sdk-python`.
- `transcript.md`: 1–2 minute studio headshot opening + closing with KodeKloud CTA.

## Package the app (1 minute)

Lambda expects `lambda_function.py` and the SDK at the root of the `.zip` file.

```bash
pip install -r requirements.txt --target package/
cp lambda_function.py package/
cd package && zip -r ../function.zip . && cd ..
```

## Console setup (2 minutes)

1. Open **AWS Lambda** → **Functions** → **Create function**.
2. Choose **Author from scratch**, enter a function name (e.g., `order-durable-demo`), and select **Python 3.14** (or **Python 3.13**).
3. Expand **Additional configurations** and enable **Durable execution** (set an execution timeout such as `900` seconds and retention period such as `1` day).
4. Click **Create function**, then under **Code source** choose **Upload from** → **.zip file** and upload `function.zip`.
5. Ensure the handler is set to `lambda_function.lambda_handler`.

## Test it

1. Open the **Test** tab, create a test event with:

```json
{
  "orderId": "order-101"
}
```

2. Click **Test** to invoke the durable function.
3. Open the **Durable executions** tab on the function page to watch the execution timeline: `validate_order` and `process_payment` complete and checkpoint, the function suspends during the 10-second `wait`, and then resumes to run `confirm_order`.

## What to show on camera

1. **Code (`lambda_function.py`)**: point out `@durable_execution`, `@durable_step`, `context.step()`, and `context.wait(Duration.from_seconds(10))`. No Step Functions JSON, no DynamoDB table.
2. **Durable executions tab**: show the step-by-step execution history and the 10-second wait where the function suspended without burning compute.
3. **Logs & replay**: highlight that when Lambda resumed after the wait, `validate_order` and the simulated `process_payment` step were restored from checkpoints instead of running a second time.

## Cleanup

Delete the Lambda function and its CloudWatch log group, plus the IAM execution role created by the console.
