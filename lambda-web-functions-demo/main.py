# Lambda Web Function - Python 3.15 (public preview)
#
# What you NO LONGER need vs a classic Lambda (Event Function):
#   - lambda_handler(event, context)    -> just a normal Flask app named `app`
#   - API Gateway / Function URL event  -> normal routes and request objects
#     parsing
#   - Mangum / aws-wsgi adapter         -> Lambda runs the HTTP server for you
#   - app.run() / gunicorn              -> Lambda loads main:app automatically
from flask import Flask, request

app = Flask(__name__)


@app.get("/")
def home():
    return {"message": "Hello from a Lambda Web Function"}


@app.get("/hello/<name>")
def hello(name):
    # Lambda adds this header to every request (and echoes it in the response)
    return {
        "message": f"Hello, {name}!",
        "request_id": request.headers.get("lambda-web-request-id"),
    }


@app.post("/orders")
def create_order():
    order = request.get_json(silent=True) or {}
    return {"order_id": order.get("order_id", "order-101"), "status": "received"}, 201
