# YouTube Demo: AWS Lambda MicroVMs

**YouTube title (main):** I Let AI Run `rm -rf /` on AWS. Here's What Happened

**Alternate titles:**
- Where Should AI-Generated Code Run? (Lambda MicroVMs Demo)
- My AI Agent Wiped the Disk, and Nothing Else Broke

A 5–7 minute demo. A cleanup script with a classic bug wipes the disk of one MicroVM. A second MicroVM from the same image is untouched, and can be suspended and resumed with its memory intact.

> The code has not been run yet. Do a full rehearsal, including cleanup, before recording.
>
> The "AI-written" script is written by hand to imitate an agent's mistake. Say so on camera, or generate one with a model and show that instead.

**Never run the `rm` command on your own machine.** It is only ever sent to the MicroVM.

## Why it survives

Each MicroVM is its own Firecracker virtual machine with its own disk and memory. Breaking one does not touch another, your account, or your laptop. We also launch it without an execution role.

The sandbox can still reach the internet by default, so this is isolation, not a network lockdown.

## Setup (off camera)

You need AWS credentials that can manage Lambda MicroVMs, S3 and IAM (including `iam:PassRole`), in a Region that offers Lambda MicroVMs.

```bash
cd lambda-microvm-demo
python3 -m venv .venv && source .venv/bin/activate
pip install -U -r requirements.txt
export AWS_REGION=us-east-1
python 1_setup.py
```

## Demo flow

| Time | Command | What to say |
| --- | --- | --- |
| 0:00–1:30 | Show `app/Dockerfile` and `app/server.py` | The sandbox runs any command we send. |
| 1:30–4:30 | `python 2_destroy.py` | One empty variable wipes the disk. The other VM is fine. |
| 4:30–6:00 | `python 3_suspend_resume.py` | Freeze it, wake it, same process and memory. |

`--no-preserve-root` is needed because GNU `rm` refuses to delete `/` without it. It is a good thing to point out: that guard only protects the literal `/` with default options.

## Cleanup

```bash
python 4_cleanup.py
```

MicroVMs and stored snapshots are billed. Check the [Lambda pricing page](https://aws.amazon.com/lambda/pricing/), and confirm in the console that nothing is left. CloudWatch log groups from the build are not deleted.

## Docs

- [Lambda MicroVMs guide](https://docs.aws.amazon.com/lambda/latest/dg/lambda-microvms-guide.html)
