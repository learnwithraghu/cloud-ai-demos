# Studio transcript: Lambda durable functions demo

## Opening

What happens when a Lambda workflow needs to pause and resume later without repeating work it has already completed?

In this demo, we’ll build an order workflow using AWS Lambda durable functions. It will validate the order, take a simulated payment, wait for thirty seconds, and then confirm the order.

Along the way, we’ll use the execution timeline and logs to see how completed steps are checkpointed, how their results are restored after the wait, and why the completed payment step doesn’t run again.

We’ll do everything in the AWS console, without setting up a database, queue, or external workflow service. Let’s get started.

## Closing

That’s how AWS Lambda durable functions can pause a workflow, resume after a wait, and continue from checkpointed results without running the completed payment step again.

If you’d like to go deeper, do check out our detailed AWS courses on KodeKloud, where you can practise these topics with hands-on labs. Visit **kodekloud.com** to explore the courses and start learning by doing.

Thanks for watching, and I’ll see you in the next video.
