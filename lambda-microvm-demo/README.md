# I Let AI Run `rm -rf /` on AWS. Here's What Happened

**Alternate titles:**
- Where Should AI-Generated Code Run? (Lambda MicroVMs Demo)
- My AI Agent Wiped the Disk, and Nothing Else Broke

Everything is done in the AWS console. You wipe one Lambda MicroVM from its browser shell and show that a second one is fine.

> **Not rehearsed.** AWS's docs describe the **Connect** shell button, but not the console screens for creating, running, suspending or terminating MicroVMs. Button and field names in those steps may differ. Do one full run before recording.

**Only type the `rm` command in the MicroVM shell, never in your own terminal.**

The spoken opening and closing are in [`transcript.md`](transcript.md).

## Files

- `sandbox.zip`: download it from GitHub and upload it to S3. It contains only the `Dockerfile`.
- `Dockerfile`: the same file, to show on screen.

## Before you record

Do one full run, then clean up (see the end), so that setup happens on camera. Use `us-east-1` and sign in with an admin user. Check that `whoami` in the MicroVM shell prints `root`; if not, the wipe removes much less.

## Demo (on camera, about 6 minutes)

The image build takes a while. Cut the wait in editing.

### 1. Upload the code

1. **S3** > **Create bucket**. Name it `ai-sandbox-demo-<your-account-id>`. Keep the defaults.
2. Open the bucket > **Upload** > add `sandbox.zip` > **Upload**.

### 2. Create the build role

1. **IAM** > **Roles** > **Create role** > **Custom trust policy**, and paste:

```json
{
  "Version": "2012-10-17",
  "Statement": [
    { "Effect": "Allow", "Principal": { "Service": "lambda.amazonaws.com" }, "Action": "sts:AssumeRole" }
  ]
}
```

2. Skip the permissions page, name it `ai-sandbox-build`, and create it.
3. Open the role > **Add permissions** > **Create inline policy** > **JSON**, paste this with your bucket name, and save it:

```json
{
  "Version": "2012-10-17",
  "Statement": [
    { "Effect": "Allow", "Action": "s3:GetObject", "Resource": "arn:aws:s3:::YOUR-BUCKET-NAME/*" },
    {
      "Effect": "Allow",
      "Action": ["logs:CreateLogGroup", "logs:CreateLogStream", "logs:PutLogEvents"],
      "Resource": "arn:aws:logs:*:*:*"
    }
  ]
}
```

### 3. Build the MicroVM image

Show the `Dockerfile` first.

1. **Lambda** > **MicroVMs** > create a MicroVM image.
2. Name: `ai-sandbox`. Code artifact: `s3://YOUR-BUCKET-NAME/sandbox.zip`. Base image: `al2023-1`. Build role: `ai-sandbox-build`. No hooks.
3. Wait until the image state is **Created**. If it fails, read the log group `/aws/lambda-microvms/ai-sandbox` in CloudWatch.

### 4. Run two MicroVMs

Run the `ai-sandbox` image twice, both times with:

- Ingress connector: **SHELL_INGRESS** (without it, Connect does not work)
- Execution role: none
- Maximum duration: 1 hour, so a forgotten one stops itself

Call one the **victim** and the other the **bystander**, and note their IDs.

### 5. Show what you built

Open the `ai-sandbox` image and show the two running MicroVMs.

Explain: One image, two MicroVMs. Think of them as two identical disposable computers.

### 6. Connect to the victim

Select the victim > **Connect**, then run:

```sh
whoami
ls /
```

Explain: A normal Linux machine.

If `whoami` does not print `root`, the wipe removes much less. Find that out in rehearsal.

### 7. The AI's cleanup script

```sh
BUILD_DIR=""
```

Explain: this script was meant to delete a build folder. But the variable is empty, so the path is just slash.

Then run:

```sh
rm -rf --no-preserve-root "$BUILD_DIR/"
ls /
echo /*
```

Explain: `ls` is gone. The tool that lists files deleted itself. The shell is still in memory, so `echo` can show what's left.

`--no-preserve-root` is there because `rm` refuses to delete `/` without it. Errors about `/proc` and `/sys` are expected.

The script is written by hand to imitate an AI mistake. Call it "a script an AI could easily write", unless you generate one with a model on camera.

### 8. The bystander is fine

Select the bystander > **Connect**:

```sh
ls /
echo "agent was halfway through its task" > /tmp/note
```

Explain: Same image, same account, and nothing happened to it.

### 9. Suspend and resume

Select the bystander > **Suspend**. When it shows suspended, **Resume**, then **Connect** again:

```sh
cat /tmp/note
```

Explain: Frozen, woken up, and the work is still there.

## Cleanup (after recording)

1. **Lambda** > **MicroVMs**: terminate both MicroVMs.
2. Delete the `ai-sandbox` image.
3. **S3**: empty the bucket, then delete it.
4. **IAM**: delete the `ai-sandbox-build` role.
5. **CloudWatch** > **Log groups**: delete `/aws/lambda-microvms/ai-sandbox`.

MicroVMs and stored snapshots are billed. Check the [Lambda pricing page](https://aws.amazon.com/lambda/pricing/).

## Docs

- [Lambda MicroVMs guide](https://docs.aws.amazon.com/lambda/latest/dg/lambda-microvms-guide.html)
- [Shell access and troubleshooting](https://docs.aws.amazon.com/lambda/latest/dg/microvms-troubleshooting.html)
