# Studio transcript: AWS Lambda Web Functions

## Opening

What if your Python web app could run on AWS Lambda exactly as it is—no handler, no API Gateway, no adapter?

In late 2026, AWS released Lambda Web Functions, and in November 2026 added Python 3.15 support in public preview. The difference from a classic Lambda—now called an Event Function—is night and day. An Event Function expects a lambda handler, sits behind API Gateway or a Function URL, needs an adapter for frameworks like Flask, and serves one request at a time per environment. A Web Function flips that: you deploy your web app directly, Lambda runs the HTTP server with a built-in HTTPS endpoint and immutable revisions, and one environment handles up to one hundred and twenty-eight concurrent requests.

This is a big shift for AI workloads too. AI backends, chatbots, and agents are mostly built in Python and spend most of their time waiting on model responses. With Web Functions, you pay for active CPU time instead of idle wait time—so you're not billed just for waiting on an LLM.

Let's practice hands on with a quick demo in KodeKloud Lab—your personal practice playground, where you learn by practicing and learn by doing, just like this.

## Closing

That's how AWS Lambda Web Functions run a plain Flask app directly on Lambda, with a built-in HTTPS endpoint and no handler, adapter, or API Gateway in between.

If you'd like to go deeper, do check out our detailed AWS courses on KodeKloud, where you can practise these topics with hands-on labs. Visit **kodekloud.com** to explore the courses and start learning by doing.

Before you go, let me know in the comment box: which Python framework would you deploy first on a Lambda Web Function—Flask, FastAPI, or Django—and would you like a follow-up video building an AI chatbot on it?

Thanks for watching, and I'll see you in the next video.
