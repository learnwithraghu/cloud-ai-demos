---
name: demo-builder
description: Build or simplify a YouTube demo folder in this repo (code or AWS console steps, README, transcript, diagram). Use when the user picks a video idea, asks for a demo, or says a demo is too complex or unclear.
---

# Demo builder

**Keep it simple.** A student should follow the whole demo on screen. Use the fewest files, commands and lines that work.

## Folder

```text
<topic>-demo/
  README.md            recording guide
  transcript.md        spoken opening and closing
  architecture.drawio  one small diagram
  ...                  only the files the demo itself needs
```

## Code demos (Tesla T4)

- One short script. No helper modules, wrappers or extra options.
- Put example data in plain text files.
- If the title gives a number ("20 lines"), the code must match it.
- Get models with a command students can see. Use `ollama pull` when Ollama can do the job; otherwise use `hf download` and tell the user why.

## AWS demos

- AWS console only. No setup or cleanup scripts.
- The README gives the console steps, including cleanup after recording.
- Run destructive commands only inside a disposable sandbox.

## README

A guide, not a script:

1. **Before you record:** rehearsal and tuning only.
2. **Demo:** numbered steps in recording order, including setup. Each has the command or clicks and a short note on what to explain.
3. **Cleanup**, if anything costs money.

## Transcript

Follow `.agents/skills/youtube-transcript/SKILL.md`.

## Checking

- Don't run or test on the user's machine. They test on their GPU machine or AWS account.
- Check for basic mistakes by reading and parsing the code.
- Look up new APIs and console steps in official docs. Mark what you couldn't confirm.
- Say plainly that the demo has not been run.
