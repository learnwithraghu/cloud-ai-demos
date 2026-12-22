# YouTube Demo: AWS Lambda Durable Functions

**YouTube title (main):** AWS Lambda Durable Functions Explained: Pause & Resume Without Repeating Work

**Alternate titles:**
- This AWS Lambda Pauses for 30 Seconds and Never Re-Runs Payments
- Stateful Workflows in AWS Lambda — No Step Functions, No Database

A clean, 5-minute console-only demo in Python showing how AWS Lambda durable functions pause, resume, and skip already-completed steps, with no database, queue, or Step Functions.

## The flow

```text
Step 1: charge-card  →  Wait 30 seconds  →  Step 2: send-receipt
```

After the 30-second wait, Lambda resumes from the checkpoint and runs `send-receipt`. `charge-card` is **not** executed a second time.

## Files

- `lambda_function.py`: paste-ready Python durable function.
- `test-event.json`: minimal test event (`{ "order_id": "order-101" }`).
- `transcript.md`: 1–2 minute studio headshot opening + closing with KodeKloud CTA.

## Console setup (2 minutes)

1. Open **AWS Lambda** → **Create function** → **Author from scratch**.
2. Choose a **Python** runtime (the newest one offered, for example Python 3.14) and enable **Durable execution** (under **Configuration → Durable execution** if it isn't on the create screen).
3. Open the **Code** tab, replace `lambda_function.py` with the file contents, and click **Deploy**.
4. Open the **Test** tab, paste `test-event.json`, and click **Test**.

If the console reports that `aws_durable_execution_sdk_python` is missing, package the function with the SDK instead:

```bash
pip install aws-durable-execution-sdk-python --target package/
cp lambda_function.py package/
cd package && zip -r ../function.zip . && cd ..
```

## What to show on camera

1. **Code (`lambda_function.py`)**: point out the three building blocks: `@durable_execution`, `context.step(...)`, and `context.wait(Duration.from_seconds(30))`.
2. **Execution timeline**: show `charge-card` completing, the function pausing during the 30-second wait, and then `send-receipt` running.
3. **Logs**: confirm `Charging card for order-101` appears only **once**, even though the function paused and resumed.

## Cleanup

Delete the Lambda function from the AWS console when you're done recording.
