import { BedrockRuntimeClient, ConverseCommand } from "@aws-sdk/client-bedrock-runtime";

const MODEL_ID = process.env.MODEL_ID;
const MAX_HISTORY = 20;
const SYSTEM_PROMPT =
  "You are a concise, friendly assistant. Keep answers short.";

const HTML = `<!doctype html>
<html>
<head>
<meta charset="utf-8" />
<meta name="viewport" content="width=device-width, initial-scale=1" />
<title>Chat on Lambda</title>
<style>
  body { font-family: system-ui, sans-serif; max-width: 640px; margin: 2rem auto; padding: 0 1rem; color: #1a1a1a; }
  h1 { font-size: 1.4rem; }
  #chat { display: flex; flex-direction: column; gap: 0.5rem; min-height: 300px; margin: 1rem 0; }
  .user, .assistant { max-width: 80%; padding: 0.6rem 0.9rem; border-radius: 12px; white-space: pre-wrap; }
  .user { align-self: flex-end; background: #2563eb; color: #fff; }
  .assistant { align-self: flex-start; background: #e5e7eb; }
  form { display: flex; gap: 0.5rem; }
  input { flex: 1; padding: 0.6rem; border: 1px solid #d1d5db; border-radius: 8px; font-size: 1rem; }
  button { padding: 0.6rem 1.2rem; border: 0; border-radius: 8px; background: #2563eb; color: #fff; font-size: 1rem; cursor: pointer; }
</style>
</head>
<body>
  <h1>Chat on Lambda</h1>
  <div id="chat"></div>
  <form id="form">
    <input id="input" autocomplete="off" placeholder="Ask something..." />
    <button>Send</button>
  </form>
<script>
var history = [];
var chat = document.getElementById("chat");
var form = document.getElementById("form");
var input = document.getElementById("input");

function addBubble(role, text) {
  var div = document.createElement("div");
  div.className = role;
  div.textContent = text;
  chat.appendChild(div);
  chat.scrollTop = chat.scrollHeight;
}

form.addEventListener("submit", function (event) {
  event.preventDefault();
  var text = input.value.trim();
  if (!text) return;
  input.value = "";
  addBubble("user", text);
  history.push({ role: "user", content: text });

  fetch("/api/chat", {
    method: "POST",
    headers: { "content-type": "application/json" },
    body: JSON.stringify({ messages: history }),
  })
    .then(function (response) { return response.json(); })
    .then(function (data) {
      if (data.text) {
        addBubble("assistant", data.text);
        history.push({ role: "assistant", content: data.text });
      } else {
        addBubble("assistant", "Error: " + (data.error || "unknown"));
      }
    })
    .catch(function (err) { addBubble("assistant", "Error: " + err); });
});
</script>
</body>
</html>`;

const json = (statusCode, payload) => ({
  statusCode,
  headers: { "content-type": "application/json" },
  body: JSON.stringify(payload),
});

export const handler = async (event) => {
  const method = event.requestContext?.http?.method;
  const path = event.rawPath || "/";

  if (method === "GET" && (path === "/" || path === "")) {
    return {
      statusCode: 200,
      headers: { "content-type": "text/html; charset=utf-8" },
      body: HTML,
    };
  }

  if (method === "POST" && path === "/api/chat") {
    let body;
    try {
      const raw = event.isBase64Encoded
        ? Buffer.from(event.body, "base64").toString("utf8")
        : event.body;
      body = JSON.parse(raw);
    } catch {
      return json(400, { error: "Expected a JSON body." });
    }

    const history = Array.isArray(body.messages) ? body.messages : [];
    if (history.length === 0) {
      return json(400, { error: "Expected a messages array." });
    }
    if (!MODEL_ID) {
      return json(500, {
        error:
          "MODEL_ID environment variable is not set. Add it in the Lambda console (Configuration → Environment variables) with a Bedrock model ID you have access to.",
      });
    }

    const bedrockMessages = history.slice(-MAX_HISTORY).map((message) => ({
      role: message.role === "assistant" ? "assistant" : "user",
      content: [{ text: String(message.content ?? "") }],
    }));

    try {
      const client = new BedrockRuntimeClient({});
      const result = await client.send(
        new ConverseCommand({
          modelId: MODEL_ID,
          system: [{ text: SYSTEM_PROMPT }],
          messages: bedrockMessages,
        }),
      );
      const text =
        result.output?.message?.content
          ?.map((part) => part.text)
          .filter(Boolean)
          .join("\n") || "(empty reply)";
      return json(200, { text });
    } catch (error) {
      console.error(error);
      return json(500, { error: error.message });
    }
  }

  return json(404, { error: "Not found." });
};
