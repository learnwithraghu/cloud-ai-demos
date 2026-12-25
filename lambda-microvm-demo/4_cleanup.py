"""Terminate the MicroVMs and delete the image, bucket and role."""
import boto3
from botocore.exceptions import ClientError

from microvm import REGION, STATE, client, load_state

state = load_state()


def attempt(label, action):
    try:
        action()
        print("done:", label)
        return True
    except ClientError as error:
        print("skipped:", label, "-", error.response["Error"]["Message"])
        return False


results = []
for name in ("victim", "bystander"):
    if name in state:
        attempt(f"terminate {name}", lambda: client.terminate_microvm(microvmIdentifier=state[name]["id"]))

if "image_arn" in state:
    results.append(attempt("delete image", lambda: client.delete_microvm_image(imageIdentifier=state["image_arn"])))

if "bucket" in state:
    s3 = boto3.client("s3", region_name=REGION)
    iam = boto3.client("iam")
    attempt("delete zip", lambda: s3.delete_object(Bucket=state["bucket"], Key="app.zip"))
    results.append(attempt("delete bucket", lambda: s3.delete_bucket(Bucket=state["bucket"])))
    attempt("delete role policy", lambda: iam.delete_role_policy(RoleName=state["role_name"], PolicyName="build"))
    results.append(attempt("delete role", lambda: iam.delete_role(RoleName=state["role_name"])))

if all(results):
    STATE.unlink(missing_ok=True)
else:
    print("Something is left over. .state.json is kept so you can run this again.")
