# I Let AI Run `rm -rf /` on AWS. Here's What Happened

**Alternate titles:**
- Where Should AI-Generated Code Run? (Lambda MicroVMs Demo)
- My AI Agent Wiped the Disk, and Nothing Else Broke

Everything is done in the AWS console. You wipe one Lambda MicroVM from its browser shell and show that a second one is fine.

> **Not rehearsed.** AWS's docs describe the **Connect** shell button, but not the console screens for creating, running, suspending or terminating MicroVMs. Button and field names in those steps may differ. Do one full run before recording.

**Only type the `rm` command in the MicroVM shell, never in your own terminal.**

## Files

- `sandbox.zip`: upload this to S3. It contains only the `Dockerfile`.
- `Dockerfile`: the same file, so you can show it on screen.

## Part A: Setup (before recording)

Pick one Region and stay in it. Use `us-east-1` (the one in AWS's examples). Sign in with an admin user.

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

1. **Lambda** > **MicroVMs** > create a MicroVM image.
2. Name: `ai-sandbox`. Code artifact: `s3://YOUR-BUCKET-NAME/sandbox.zip`. Base image: `al2023-1`. Build role: `ai-sandbox-build`. No hooks.
3. Wait until the image state is **Created**. If it fails, read the log group `/aws/lambda-microvms/ai-sandbox` in CloudWatch.

### 4. Run two MicroVMs

Run the `ai-sandbox` image twice, both times with:

- Ingress connector: **SHELL_INGRESS** (without it, Connect does not work)
- Execution role: none
- Maximum duration: 1 hour, so a forgotten one stops itself

Call them **victim** and **bystander** in your notes, using their IDs. Start them just before recording.

## Part B: Record (about 6 minutes)

### Opening (headshot)

> "AI agents don't just chat anymore. They write code, and they run it.
> So what happens when that code is wrong? One empty variable can turn a cleanup script into a command that deletes everything.
> AWS Lambda MicroVMs, launched in June 2026, give that code its own small virtual machine, with its own disk and memory.
> So let's do the thing you should never do, and see what survives.
> Let's practice hands on with a quick demo in KodeKloud Lab—your personal practice playground, where you learn by practicing and learn by doing, just like this."

### Step 1: show the image (1 minute)

Open the `ai-sandbox` image and show the two running MicroVMs.

> "One image, two MicroVMs. Think of them as two identical disposable computers."

### Step 2: connect to the victim (1 minute)

Select the victim > **Connect**, then run:

```sh
whoami
ls /
```

> "A normal Linux machine."

If `whoami` does not print `root`, the wipe removes much less. Find that out in rehearsal.

### Step 3: the AI's cleanup script (2 minutes)

```sh
BUILD_DIR=""
```

> "This script was meant to delete a build folder. But the variable is empty, so the path is just slash."

Pause, then run:

```sh
rm -rf --no-preserve-root "$BUILD_DIR/"
ls /
echo /*
```

> "`ls` is gone. The tool that lists files deleted itself. The shell is still in memory, so `echo` can show what's left."

`--no-preserve-root` is there because `rm` refuses to delete `/` without it. Errors about `/proc` and `/sys` are expected.

The script is written by hand to imitate an AI mistake. Say "a script an AI could easily write", unless you generate one with a model on camera.

### Step 4: the bystander is fine (1 minute)

Select the bystander > **Connect**:

```sh
ls /
echo "agent was halfway through its task" > /tmp/note
```

> "Same image, same account, and nothing happened to it."

### Step 5: suspend and resume (1 minute)

Select the bystander > **Suspend**. When it shows suspended, **Resume**, then **Connect** again:

```sh
cat /tmp/note
```

> "Frozen, woken up, and the work is still there."

### Closing (headshot)

> "We wiped a whole disk, and the damage stayed inside one MicroVM.
> If your agent runs code, give it a place where being wrong is cheap.
> If you'd like to go deeper, do check out our detailed courses on KodeKloud, where you can practise these topics with hands-on labs. Visit kodekloud.com to explore the courses and start learning by doing.
> Tell me in the comments: what's the worst command you've ever run by accident?
> Thanks for watching, and I'll see you in the next video."

## Part C: Cleanup

1. **Lambda** > **MicroVMs**: terminate both MicroVMs.
2. Delete the `ai-sandbox` image.
3. **S3**: empty the bucket, then delete it.
4. **IAM**: delete the `ai-sandbox-build` role.
5. **CloudWatch** > **Log groups**: delete `/aws/lambda-microvms/ai-sandbox`.

MicroVMs and stored snapshots are billed. Check the [Lambda pricing page](https://aws.amazon.com/lambda/pricing/).

## Docs

- [Lambda MicroVMs guide](https://docs.aws.amazon.com/lambda/latest/dg/lambda-microvms-guide.html)
- [Shell access and troubleshooting](https://docs.aws.amazon.com/lambda/latest/dg/microvms-troubleshooting.html)
