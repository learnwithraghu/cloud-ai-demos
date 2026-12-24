# YouTube Demo: AWS Lambda Web Functions (Python)

**YouTube title (main):** AWS Lambda Web Functions Explained: Run Your Flask App on Lambda As Is

**Alternate titles:**
- No Handler, No API Gateway: Lambda Now Runs Your Web App Directly
- Lambda Web Functions in Python — A Live HTTPS URL From a Plain Flask App

A clean, 5-minute demo showing Lambda Web Functions, a new type of Lambda function that runs your web app as an HTTP server and gives it a built-in HTTPS endpoint. The Flask app needs no `lambda_handler`, no API Gateway, and no adapter.

## Before vs now

```mermaid
flowchart LR
  subgraph before [Classic Lambda]
    C1[Client] --> APIGW[API Gateway or Function URL] --> H["lambda_handler(event, context)"] --> AD[Mangum or aws-wsgi adapter] --> F1[Flask app]
  end
  subgraph now [Lambda Web Function]
    C2[Client] --> EP[Built-in HTTPS endpoint] --> F2["Flask app (main:app)"]
  end
```

| | Classic Lambda (Event Function) | Lambda Web Function |
| --- | --- | --- |
| Entry point | `lambda_handler(event, context)` | A web app callable named `app` in `main.py` |
| HTTP front door | API Gateway or Function URL | Built-in HTTPS endpoint |
| Framework glue | Adapter such as Mangum or aws-wsgi | None, Lambda runs the HTTP server |
| Concurrency | One request per execution environment | Up to 128 concurrent requests per execution environment |

## Files

- `main.py`: the Flask app. Its header comments list what you no longer need compared with a classic Lambda.
- `requirements.txt`: `flask` (pure Python, so no platform-specific packaging).
- `transcript.md`: 1–2 minute studio headshot opening + closing with KodeKloud CTA.

## Package the app (1 minute)

Lambda expects `main.py` and its dependencies at the root of the .zip file.

```bash
pip install -r requirements.txt --target package/
cp main.py package/
cd package && zip -r ../function.zip . && cd ..
```

## Console setup (2 minutes)

1. Open **AWS Lambda** → **Web Functions** → **Create Web Function**.
2. Enter a function name, choose the **python3.15** runtime (public preview), and set **Code source** to **Upload ZIP file** with `function.zip`.
3. Under **Endpoint configuration**: type **Home-Region**, authentication **Application-managed authentication**, auto deployment **Latest revision**.
4. Click **Create Web Function** and wait for the endpoint to show **Active**.

The console creates the execution role and a versioned S3 bucket for your code. Each revision is an immutable snapshot of your code and configuration.

## Test it

```bash
ENDPOINT=https://<your-endpoint-domain>

curl $ENDPOINT/
curl -i $ENDPOINT/hello/kodekloud
curl -X POST $ENDPOINT/orders -H "Content-Type: application/json" -d '{"order_id": "order-101"}'
```

## What to show on camera

1. **Code (`main.py`)**: read the header comments. There's no handler, no event parsing, no adapter, just a Flask app named `app`.
2. **Endpoint**: the HTTPS URL appears with the function. No API Gateway was created.
3. **Response**: `curl -i` shows the `lambda-web-request-id` header that Lambda adds to every request, which is also echoed in the JSON body.

## Cleanup

Delete the Web Function and its endpoint, then the S3 bucket and IAM execution role the console created.

> Python 3.15 for Web Functions is in public preview, so don't use it for production workloads.
