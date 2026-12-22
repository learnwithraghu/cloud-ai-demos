# YouTube Demo: Build an AI Chatbot on Lambda (Console Only)

**YouTube title (main):** Build an AI Chatbot on AWS Lambda in 5 Minutes (No Servers, No API Gateway)

**Alternate titles:**
- One Lambda File, One Live URL: Serverless AI Chatbot With Amazon Bedrock
- The Simplest Way to Host an AI Chatbot on AWS (Console Only)

A 5–7 minute, console-only demo: a working AI chatbot on a live HTTPS URL, built entirely in the AWS console. One Lambda function serves the chat page and answers through Amazon Bedrock. No server to manage, no container, no API Gateway.

## The story

The browser keeps the conversation history and sends it with every message, so the function stays stateless:

```text
GET  /         → serve the chat page
POST /api/chat → send history to Bedrock → return the reply
```

The important moment is typing a question into the live URL and watching the answer appear — a real chatbot, live in minutes, built from one file.

**Opening hook:**

> “A working AI chatbot on the internet in five minutes — no server to manage, no API Gateway to wire up. Watch.”

## Files

- `index.mjs` — paste-ready chatbot function (page + Bedrock call in one file).
- `README.md` — setup, recording guide, and cleanup.
- `transcript.md` — studio opening and closing lines.

No npm install or deployment package is required: the Node.js 24 Lambda runtime includes the AWS SDK, so `@aws-sdk/client-bedrock-runtime` imports work out of the box.

## 1. Enable Bedrock model access (one-time, before recording)

1. Open the **Amazon Bedrock console** in your demo region.
2. Choose **Model access → Manage model access**, and enable one text model (for example Amazon Nova Lite or a Claude Haiku model).
3. Copy the model ID of the enabled model from the Bedrock playground — for example, in US East (N. Virginia), Amazon Nova Lite is `us.amazon.nova-lite-v1:0`. You'll paste this into the function in step 3.

Model access approval is usually immediate for Amazon-owned models; if a model requires approval, pick one that doesn't.

## 2. Create the function

1. Open the **AWS Lambda console**.
2. Choose **Create function → Author from scratch**.
3. Enter:
   - **Function name:** `lambda-chatbot-demo`
   - **Runtime:** **Node.js 24**
4. Keep the default option to create a new execution role, then create the function.

## 3. Add the code and the model ID

1. Open the function's **Code** tab and replace `index.mjs` with the contents of this folder's [`index.mjs`](./index.mjs).
2. Choose **Deploy**.
3. Go to **Configuration → Environment variables → Edit**, and add:
   - **Key:** `MODEL_ID`
   - **Value:** the model ID you copied in step 1

If you skip this, the chat page still loads but replies with a friendly setup error — that's by design, so a missing model never looks like a broken demo.

## 4. Allow the function to call Bedrock

1. Go to **Configuration → Permissions** and click the execution role.
2. In the IAM console, choose **Add permissions → Create inline policy → JSON**, and paste:

   ```json
   {
     "Version": "2012-10-17",
     "Statement": [
       {
         "Effect": "Allow",
         "Action": "bedrock:InvokeModel",
         "Resource": "*"
       }
     ]
   }
   ```

3. Name it `chatbot-demo-invoke` and save.

Point out only one idea while doing this: the function's role — not the function — holds the permission to call Bedrock.

## 5. Give it a public URL

1. Go to **Configuration → Function URL → Create function URL**.
2. Set **Auth type:** `NONE`.
3. Copy the Function URL and open it in a browser.
4. Chat with it: ask something simple, then a follow-up that uses context from the first message, to show the history is working.

`NONE` means anyone with the URL can use it — say that on camera, and keep the demo function disposable.

### Expected result

A minimal chat page titled **Chat on Lambda**. Questions get Bedrock replies; follow-up questions remember the earlier turns, because the browser sends the whole history with each request and the function stores nothing.

## 6. Recording runbook

| Time | Screen | What to say |
| --- | --- | --- |
| 0:00–0:30 | Finished chat page from rehearsal | “This chatbot is one Lambda function. Let’s build it from scratch.” |
| 0:30–1:00 | Bedrock console | “One-time setup: enable model access, copy the model ID.” |
| 1:00–1:45 | Create-function screen | “A normal Lambda function, Node.js 24, default role.” |
| 1:45–3:00 | `index.mjs` | “The page and the Bedrock call are one file. The browser sends the history; the function stays stateless.” |
| 3:00–3:45 | Environment variables | “MODEL_ID points at the model we enabled.” |
| 3:45–4:30 | Role permissions | “One inline policy: the role may invoke Bedrock. Functions don’t call Bedrock — roles do.” |
| 4:30–5:15 | Function URL settings | “Function URL: a public HTTPS endpoint on the function itself. No API Gateway.” |
| 5:15–6:30 | Live chat | Ask a question, then a context follow-up. “Same function, no database — the browser is the memory.” |
| Final 30 sec | Function config | Recap: one file, one URL, stateless by design. |

## 7. Before recording

- Complete model access the day before; do not request access on camera.
- Rehearse the full flow once, including the inline-policy paste.
- Increase browser zoom so code, JSON, and the chat page are readable.
- Hide account IDs and the Function URL after showing the chat.
- Prepare two demo prompts in advance (one question, one context follow-up).
- Don't commit real secrets anywhere; there are none in this demo — keep it that way.

## Production notes

Keep these as closing notes rather than adding them to the demo:

- `Auth type: NONE` is for demos only. Real deployments should use IAM auth, a custom authorizer, or put the URL behind CloudFront with access control.
- Tighten the Bedrock policy's `Resource` to the specific model ARNs you use instead of `*`.
- Trim or cap client-sent history in production — this demo slices the last 20 turns server-side as a safety net.
- Upgrade path: stream tokens to the page with `InvokeModelWithResponseStream` for a more responsive feel.
- Bedrock Guardrails can add content filtering in front of the model.

## Cleanup

After recording:

1. Delete the `lambda-chatbot-demo` function.
2. Delete its CloudWatch log group: `/aws/lambda/lambda-chatbot-demo`.
3. Delete the console-created IAM execution role and the `chatbot-demo-invoke` inline policy goes with it.

Total cost of the demo: Lambda free tier covers the function; Bedrock charges only for the tokens you chat — a few pennies at most.

## References

- [Lambda Function URLs](https://docs.aws.amazon.com/lambda/latest/dg/urls-configuration.html)
- [Bedrock Converse API](https://docs.aws.amazon.com/bedrock/latest/userguide/conversation-inference.html)
- [Bedrock model access](https://docs.aws.amazon.com/bedrock/latest/userguide/model-access.html)
- [AWS Lambda pricing](https://aws.amazon.com/lambda/pricing/)
