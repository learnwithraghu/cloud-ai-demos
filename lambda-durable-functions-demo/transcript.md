# Studio transcript: AWS Lambda Durable Functions

## Opening

What if a single AWS Lambda function could pause for hours—or even months—without costing you a cent while it waits, and pick up right where it left off?

Normally, Lambda functions are stateless and short-lived. If you need a multi-step workflow that validates an order, processes a payment, waits for confirmation, and finishes up, you've had to stitch together Step Functions, queues, and a database just to track state.

At re:Invent 2025, AWS introduced Lambda Durable Functions, and it changes how you build workflows on Lambda. You write normal Python code in one function. You wrap each unit of work in a durable step, and Lambda automatically checkpoints the result. When you hit a wait, Lambda suspends your function and exits—so you aren't paying for idle compute. When the wait finishes, Lambda replays your function, restores the completed steps from their checkpoints, and continues from the next line.

This is huge for AI agents and human-in-the-loop workflows too. Agents often run multi-step tool calls, wait for external approvals, or pause between long-running tasks—and now you can orchestrate that in plain Python without managing extra infrastructure.

Let's practice hands on with a quick demo in KodeKloud Lab—your personal practice playground, where you learn by practicing and learn by doing, just like this.

## Closing

That's how AWS Lambda Durable Functions run a multi-step workflow in plain Python—checkpointing each step, pausing during a wait with zero compute cost, and restoring completed steps like our simulated payment from checkpoints on replay.

If you'd like to go deeper, do check out our detailed AWS courses on KodeKloud, where you can practise these topics with hands-on labs. Visit **kodekloud.com** to explore the courses and start learning by doing.

Before you go, let me know in the comment box: would you replace Step Functions with Lambda Durable Functions for your next workflow, or keep Step Functions for visual orchestration?

Thanks for watching, and I'll see you in the next video.
