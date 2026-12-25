"""Run once, before recording: create the bucket, the build role and the MicroVM image."""
import io
import json
import time
import zipfile
from pathlib import Path

import boto3
from botocore.exceptions import ClientError

from microvm import NAME, REGION, client, save_state

account = boto3.client("sts").get_caller_identity()["Account"]
bucket = f"{NAME}-{account}-{REGION}"
role_name = f"{NAME}-build-{REGION}"

print("1. S3 bucket for the code")
s3 = boto3.client("s3", region_name=REGION)
location = {} if REGION == "us-east-1" else {"CreateBucketConfiguration": {"LocationConstraint": REGION}}
try:
    s3.create_bucket(Bucket=bucket, **location)
except s3.exceptions.BucketAlreadyOwnedByYou:
    pass

print("2. Zip the Dockerfile and server, then upload")
archive = io.BytesIO()
app = Path(__file__).with_name("app")
with zipfile.ZipFile(archive, "w") as z:
    for file in ("Dockerfile", "server.py"):
        z.write(app / file, file)
s3.put_object(Bucket=bucket, Key="app.zip", Body=archive.getvalue())

print("3. IAM role that Lambda uses to build the image")
iam = boto3.client("iam")
trust = {
    "Version": "2012-10-17",
    "Statement": [{"Effect": "Allow", "Principal": {"Service": "lambda.amazonaws.com"}, "Action": "sts:AssumeRole"}],
}
policy = {
    "Version": "2012-10-17",
    "Statement": [
        {"Effect": "Allow", "Action": "s3:GetObject", "Resource": f"arn:aws:s3:::{bucket}/*"},
        {
            "Effect": "Allow",
            "Action": ["logs:CreateLogGroup", "logs:CreateLogStream", "logs:PutLogEvents"],
            "Resource": "arn:aws:logs:*:*:*",
        },
    ],
}
try:
    iam.create_role(RoleName=role_name, AssumeRolePolicyDocument=json.dumps(trust))
except iam.exceptions.EntityAlreadyExistsException:
    pass
iam.put_role_policy(RoleName=role_name, PolicyName="build", PolicyDocument=json.dumps(policy))
role_arn = iam.get_role(RoleName=role_name)["Role"]["Arn"]
time.sleep(15)  # new IAM roles take a few seconds to work

print("4. Build the MicroVM image (takes a few minutes)")
try:
    image = client.create_microvm_image(
        name=NAME,
        baseImageArn=f"arn:aws:lambda:{REGION}:aws:microvm-image:al2023-1",
        buildRoleArn=role_arn,
        codeArtifact={"uri": f"s3://{bucket}/app.zip"},
        hooks={"port": 8080, "microvmImageHooks": {"ready": "ENABLED", "readyTimeoutInSeconds": 120}},
    )
except ClientError as error:
    raise SystemExit(f"{error}\nIf the image already exists, run 4_cleanup.py first.")

arn = image["imageArn"]
save_state(image_arn=arn, bucket=bucket, role_name=role_name)

while True:
    state = client.get_microvm_image(imageIdentifier=arn)["state"]
    print("   ", state)
    if state == "CREATED":
        break
    if "FAILED" in state:
        raise SystemExit("Build failed. Check the build logs in CloudWatch.")
    time.sleep(15)
print("Ready to record.")
