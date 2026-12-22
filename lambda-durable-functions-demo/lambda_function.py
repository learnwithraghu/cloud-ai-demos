from aws_durable_execution_sdk_python import (
    DurableContext,
    StepContext,
    durable_execution,
    durable_step,
)
from aws_durable_execution_sdk_python.config import Duration


@durable_step
def charge_card(step_context: StepContext, order_id: str) -> dict:
    step_context.logger.info(f"Charging card for {order_id}")  # simulated payment
    return {"payment_id": f"pay-{order_id}", "status": "paid"}


@durable_step
def send_receipt(step_context: StepContext, order_id: str, payment_id: str) -> dict:
    step_context.logger.info(f"Sending receipt for {payment_id}")
    return {"order_id": order_id, "status": "confirmed"}


@durable_execution
def lambda_handler(event: dict, context: DurableContext) -> dict:
    order_id = event.get("order_id", "order-101")

    # Step 1: runs once, result is checkpointed
    payment = context.step(charge_card(order_id), name="charge-card")

    # Pause for 30 seconds without paying for idle compute
    context.wait(Duration.from_seconds(30), name="wait-30s")

    # Step 2: runs after the wait. charge-card is NOT run again.
    receipt = context.step(
        send_receipt(order_id, payment["payment_id"]), name="send-receipt"
    )

    return {"payment": payment, "receipt": receipt}
