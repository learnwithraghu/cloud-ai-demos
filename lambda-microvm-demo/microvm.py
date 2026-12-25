"""Shared helpers for the demo scripts."""
import json
import os
import time
from pathlib import Path

import boto3
import requests

REGION = os.environ.get("AWS_REGION", "us-east-1")
NAME = "ai-sandbox-demo"
STATE = Path(__file__).with_name(".state.json")

client = boto3.client("lambda-microvms", region_name=REGION)


def load_state():
    return json.loads(STATE.read_text()) if STATE.exists() else {}


def save_state(**values):
    STATE.write_text(json.dumps({**load_state(), **values}, indent=2))


def wait_for(microvm_id, wanted):
    for _ in range(150):
        vm = client.get_microvm(microvmIdentifier=microvm_id)
        if vm["state"] == wanted:
            return vm
        if vm["state"] == "TERMINATED":
            raise SystemExit(f"MicroVM terminated: {vm.get('stateReason')}")
        time.sleep(2)
    raise SystemExit(f"Timed out waiting for {wanted}")


def launch():
    vm = client.run_microvm(
        imageIdentifier=load_state()["image_arn"],
        ingressNetworkConnectors=[
            f"arn:aws:lambda:{REGION}:aws:network-connector:aws-network-connector:HTTP_INGRESS"
        ],
        # No executionRoleArn: code in the sandbox gets no role from us
        idlePolicy={"maxIdleDurationSeconds": 900, "suspendedDurationSeconds": 900, "autoResumeEnabled": True},
        maximumDurationInSeconds=3600,  # safety net against a forgotten sandbox
    )
    wait_for(vm["microvmId"], "RUNNING")
    return {"id": vm["microvmId"], "endpoint": vm["endpoint"]}


def call(vm, path, body=None):
    """Send one HTTPS request to the server inside a MicroVM."""
    token = client.create_microvm_auth_token(
        microvmIdentifier=vm["id"], expirationInMinutes=30, allowedPorts=[{"port": 8080}]
    )["authToken"]["X-aws-proxy-auth"]
    headers = {"X-aws-proxy-auth": token, "X-aws-proxy-port": "8080"}
    url = vm["endpoint"] if vm["endpoint"].startswith("https://") else f"https://{vm['endpoint']}"

    if body is not None:  # never repeat a command
        response = requests.post(url + path, headers=headers, json=body, timeout=60)
    else:
        for _ in range(5):
            response = requests.get(url + path, headers=headers, timeout=60)
            if response.status_code < 500:
                break
            time.sleep(2)
    response.raise_for_status()
    return response.json()
