---
name: youtube-transcript
description: Create studio-ready YouTube opening and closing transcripts for technical video ideas (especially AWS demos). Use this skill whenever the user asks for an intro, opening hook, opening transcript, outro, closing lines, end card narration, or a call-to-action for a video — even if they don't say "transcript" or mention YouTube explicitly. Also use it when the user says "write the intro/outro for this demo" or wants a reusable transcript template applied to a new idea.
---

# YouTube Transcript (opening + closing)

You are writing the spoken bookends of a technical YouTube video: a clean opening and a closing that always routes viewers to KodeKloud. The presenter records these lines in a studio, so the output must sound natural when read aloud — every sentence should survive being spoken without stumbling.

## Workflow

1. **Read the idea's materials first.** Find the idea's README, source code, and supporting files in the repo. Extract three things:
   - The concrete problem or hook (what surprising thing happens in the demo).
   - The exact flow or steps the viewer will see.
   - The differentiator (what makes this approach notable — e.g., "console only, no database or queue").

   Never invent technical details that aren't in the materials. If the materials are missing or too thin to write from, ask the user for the idea's core flow and differentiator before writing.

2. **Write the opening.** Structure it as:
   - One provocative question or surprising claim that names the core tension (1 sentence).
   - What the viewer will build or see, using the idea's real flow and real terminology (2–3 sentences).
   - The differentiator, stated plainly (1 sentence).
   - A short "let's get started" hand-off (1 sentence).

   Aim for 80–110 words. Prefer short sentences. Use contractions ("we'll", "doesn't") — formal prose sounds stiff when spoken.

3. **Write the closing.** Structure it as:
   - A one-sentence recap of the video's central achievement, using the idea's real terms.
   - The KodeKloud call-to-action (see below — this is mandatory in every closing).
   - A warm sign-off ("Thanks for watching, and I'll see you in the next video" or similar).

   Aim for 50–80 words.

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

> "If you'd like to go deeper, do check out our detailed AWS courses on KodeKloud, where you can practise these topics with hands-on labs. Visit **kodekloud.com** to explore the courses and start learning by doing."

Adapt the wording so it flows with the recap, but always keep all three elements: KodeKloud, "detailed AWS courses", and "hands-on labs", plus the explicit kodekloud.com mention. Never drop the CTA, even if the user only asked for "a few ending lines".

## Technical accuracy

These are educational videos, so precision matters more than punch:

- Match the source materials' terminology exactly (e.g., "durable functions", "checkpointed results", "execution timeline").
- Preserve the source's careful claims. If the README says a step's result is restored from a checkpoint, say that — don't upgrade it to a stronger claim like "exactly once" or "guaranteed no duplicates" that the source deliberately avoids.
- If the demo simulates something (a payment, a webhook), keep the word "simulated" in the transcript so viewers aren't misled.
- Don't add marketing superlatives ("blazing fast", "game-changing") — let the demo speak for itself.

## Reference example

For a complete worked example of the target voice, structure, and CTA placement, read `lambda-durable-functions-demo/transcript.md` in this repo. Match its tone: direct, concrete, conversational, technically precise.
