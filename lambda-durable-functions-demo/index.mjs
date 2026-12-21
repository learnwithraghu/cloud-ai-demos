import { withDurableExecution } from "@aws/durable-execution-sdk-js";

const WAIT_SECONDS = 30;

export const handler = withDurableExecution(async (event, context) => {
  const { orderId, amount } = event;

  if (!orderId || typeof amount !== "number") {
    throw new Error("Expected an orderId string and a numeric amount.");
  }

  const validation = await context.step("validate-order", (stepContext) => {
    stepContext.logger.info(`Validating order ${orderId}`);

    return {
      orderId,
      status: "validated",
    };
  });

  const payment = await context.step("take-payment", (stepContext) => {
    stepContext.logger.info(
      `PAYMENT EXECUTED for ${orderId}: $${amount.toFixed(2)}`,
    );

    // Simulated payment only. Use an idempotency key for real payment APIs.
    return {
      paymentId: `pay-${orderId}`,
      status: "paid",
      amount,
    };
  });

  context.logger.info(
    `Payment checkpointed. Waiting ${WAIT_SECONDS} seconds for fulfilment.`,
  );
  await context.wait({ seconds: WAIT_SECONDS });
  context.logger.info("Wait finished. Resuming the durable execution.");

  const confirmation = await context.step("confirm-order", (stepContext) => {
    stepContext.logger.info(
      `Confirming ${orderId} with payment ${payment.paymentId}`,
    );

    return {
      orderId,
      status: "confirmed",
    };
  });

  return {
    orderId,
    status: "completed",
    steps: [validation, payment, confirmation],
  };
});
