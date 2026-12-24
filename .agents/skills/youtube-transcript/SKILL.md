---
name: youtube-transcript
description: Create studio-ready YouTube headshot opening (1–2 min) and closing transcripts for technical video ideas (AWS, cloud, AI, DevOps, etc.). Use this skill whenever the user asks for an intro, headshot, opening hook, opening transcript, outro, closing lines, end card narration, or a call-to-action for a video — even if they don't say "transcript" or mention YouTube explicitly. Also use it when the user says "write the intro/outro for this demo" or wants a reusable transcript template applied to a new idea.
---

# YouTube Transcript (1–2 min headshot opening + closing)

You are writing the spoken bookends of a technical YouTube video: a 1–2 minute studio headshot opening before jumping into the demo, and a clean closing that always routes viewers to KodeKloud. The presenter records these lines on camera in a studio, so the output must sound natural when read aloud — every sentence should survive being spoken without stumbling.

## Workflow

1. **Read the idea's materials first.** Find the idea's README, source code, and supporting files in the repo. Extract three things:
   - The concrete problem or hook (what surprising thing happens in the demo).
   - The core concept explained simply (what the viewer needs to grasp before seeing the screen).
   - The exact flow or steps the viewer will see, plus the differentiator (e.g., "runs locally on a single Tesla T4" or "console only, no database or queue").

   Never invent technical details that aren't in the materials. If the materials are missing or too thin to write from, ask the user for the idea's core flow and differentiator before writing.

2. **Write the opening (1–2 minute headshot).** Structure it as:
   - One provocative question or surprising claim that names the core tension (1–2 sentences).
   - A plain-English explanation of the core concept so a viewer watching the headshot understands *why* it matters before seeing code or a console (3–5 sentences).
   - For a new feature or launch: when it was released and why it's a big change, including why it matters in the AI space (2–3 sentences). For a concept video: why it matters now that AI is being connected to real systems.
   - The core difference or wow moment, stated cleanly (1–2 sentences). For new features, contrast the old way with the new way without dragging. Don't narrate a step-by-step demo walkthrough, and don't use "In this demo" or "In this video" phrasing.
   - This exact hand-off as the last sentence: "Let's practice hands on with a quick demo in KodeKloud Lab—your personal practice playground, where you learn by practicing and learn by doing, just like this."

   Aim for **180–260 words** (~1–2 minutes at a relaxed studio speaking pace). Prefer short sentences. Use contractions ("we'll", "doesn't") — formal prose sounds stiff when spoken.

3. **Write the closing.** Structure it as:
   - A one-sentence recap of the video's central achievement, using the idea's real terms.
   - The KodeKloud call-to-action (see below — this is mandatory in every closing).
   - A creative "let me know in the comment box" engagement hook tailored to the video (for example, asking viewers to guess a right answer, pick between two options from the demo, or tell you which related topic they want covered next).
   - A warm sign-off ("Thanks for watching, and I'll see you in the next video" or similar).

   Aim for 90–130 words.

4. **Save the output** as `transcript.md` inside the idea's directory (create one if the idea doesn't have its own directory). Use the exact template in the next section.

## Output template

ALWAYS use this exact template:

```markdown
# Studio transcript: [idea title]

## Opening

[spoken text]

## Closing

[spoken text]
```

The body under each heading must contain only spoken words. No timestamps, no screen directions, no production notes, no bullet lists in the spoken text. Production guidance belongs in the idea's README, not here.

## The KodeKloud call-to-action

Every closing must point to the website and follow this spirit:

> "If you'd like to go deeper, do check out our detailed courses on KodeKloud, where you can practise these topics with hands-on labs. Visit **kodekloud.com** to explore the courses and start learning by doing."

Adapt the course area to match the video (for example, "detailed AWS courses" for AWS videos, or "detailed cloud, DevOps, and AI courses" for broader technical demos), but always keep all three elements: KodeKloud, "detailed ... courses", and "hands-on labs", plus the explicit kodekloud.com mention. Never drop the CTA, even if the user only asked for "a few ending lines".

## Technical accuracy

These are educational videos, so precision matters more than punch:

- Match the source materials' terminology exactly (e.g., "Web Functions", "revision", "HTTPS endpoint").
- Preserve the source's careful claims. If the README says a step's result is restored from a checkpoint, say that — don't upgrade it to a stronger claim like "exactly once" or "guaranteed no duplicates" that the source deliberately avoids.
- If the demo simulates something (a payment, a webhook), keep the word "simulated" in the transcript so viewers aren't misled.
- Don't add marketing superlatives ("blazing fast", "game-changing") — let the demo speak for itself.

## Reference example

For a complete worked example of the target voice, structure, and CTA placement, read `lambda-web-functions-demo/transcript.md` in this repo. Match its tone: direct, concrete, conversational, technically precise.
