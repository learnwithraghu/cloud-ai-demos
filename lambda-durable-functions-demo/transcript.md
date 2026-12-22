# Studio transcript: AWS Lambda durable functions

## Opening

What happens when an AWS Lambda function needs to pause for thirty seconds—or even hours—and resume later without repeating work it already finished?

Normally, Lambda is stateless. If you wait inside a function, you pay for idle compute. And if the function restarts, you risk running critical steps—like charging a credit card—twice. To solve that, you usually have to wire up Step Functions, a queue, or a database just to track state.

AWS Lambda durable functions change that. They let you wrap your normal handler so each step is checkpointed automatically. When the function hits a wait, it pauses without billing you for idle compute. When it wakes back up, Lambda restores the checkpointed results and picks up right where it left off.

In this demo, we’ll keep it super clean with one short Python function right inside the AWS console. Our function will run a simulated charge-card step, pause for thirty seconds, and then send a receipt. Then we’ll check the execution timeline and logs to prove the payment step never runs a second time.

No database, no queue, no Step Functions—just one Lambda function. Let’s jump into the demo.

## Closing

That’s how AWS Lambda durable functions pause a workflow, resume after a wait, and continue from checkpointed results without running the payment step again.

If you’d like to go deeper, do check out our detailed AWS courses on KodeKloud, where you can practise these topics with hands-on labs. Visit **kodekloud.com** to explore the courses and start learning by doing.

Thanks for watching, and I’ll see you in the next video.
