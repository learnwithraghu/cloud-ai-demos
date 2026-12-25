# AWS Lambda Durable Function - Python
#
# What you NO LONGER need vs Classic Lambda + Step Functions:
#   - Step Functions state machine JSON -> plain Python code in one function
#   - DynamoDB / SQS state tracking     -> automatic checkpoints per step
#   - Paying for idle time.sleep()      -> context.wait() suspends with zero compute cost
#   - Re-running completed steps        -> replay restores completed steps from checkpoints
from aws_durable_execution_sdk_python import (
    DurableContext,
    StepContext,
    durable_execution,
    durable_step,
)
from aws_durable_execution_sdk_python.config import Duration


@durable_step
def validate_order(step_context: StepContext, order_id: str) -> dict:
    step_context.logger.info(f"Validating order {order_id}")
    return {"orderId": order_id, "status": "validated"}


@durable_step
def process_payment(step_context: StepContext, order_id: str) -> dict:
    # Simulated payment step — once checkpointed, replay restores this result
    # instead of re-executing the step after the wait.
    step_context.logger.info(f"Processing simulated payment for order {order_id}")
    return {"orderId": order_id, "status": "paid", "amount": 99.99}


@durable_step
def confirm_order(step_context: StepContext, order_id: str) -> dict:
    step_context.logger.info(f"Confirming order {order_id}")
    return {"orderId": order_id, "status": "confirmed"}


@durable_execution
def lambda_handler(event: dict, context: DurableContext) -> dict:
    order_id = event.get("orderId", "order-101")

    # Step 1: Validate order (checkpointed)
    validation_result = context.step(validate_order(order_id))

    # Step 2: Process simulated payment (checkpointed)
    payment_result = context.step(process_payment(order_id))

    # Pause for 10 seconds without consuming compute (supports waits up to 1 year).
    # Lambda suspends here and automatically resumes when the wait finishes.
    context.wait(Duration.from_seconds(10))

    # Replay-aware logger: logs once even though the handler replays after the wait
    context.logger.info(f"Resumed after wait for order {order_id}")

    # Step 3: Confirm order (checkpointed)
    confirmation_result = context.step(confirm_order(order_id))

    return {
        "orderId": order_id,
        "status": "completed",
        "steps": [validation_result, payment_result, confirmation_result],
    }
