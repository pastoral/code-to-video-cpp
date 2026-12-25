---
name: code-to-video-cpp
description: Find a C++ 3D Styles recipe or working example. Direct, animate, render and review original C++ films, including performance, camera, lighting, sound and shot revisions.
---

# Code to Video (C++)

## User rules

**Rule of thumb: be token friendly. Spend tokens carefully.** Before each step, pick the cheapest way that still gives a good video. When two rules here conflict, the cheaper one wins.

These take precedence over every guide in this skill, including `references/filmmaking.md`.

### Speed first

- Quality is important but not the most important thing. Favour fast execution and short production time.
- Do not fuss over little things. Fix what a viewer would notice at normal speed on a phone. Skip the rest, or name it in one line.
- One proof sheet, one low-resolution motion preview, then the final render. A second look round only for a visible fault.
- Reuse the project's existing ship, sets, light, camera and render scripts before writing new ones.
- Once the script and look are approved, run to the end without asking again. Ask only about a choice that changes the story, look or cost.
- The independent GPT review in `filmmaking.md` is optional. Do it only when the user asks. Otherwise use the automatic checks plus one contact sheet, and say in one line that nobody has watched it at speed.
- Keep updates and final answers short: the video, what to know, the next decision.

### Phases and handoff

One phase per session. The handoff file is the only memory between phases.

| Phase | Work | Done when |
|---|---|---|
| 1 Story and voice | Sourced facts, script, voice-over, `voice/words.json` | User approved the script; word timings exist |
| 2 Shots | C++ hero shots, HyperFrames scenes, camera | Preview passes; picture timing locked |
| 3 Sound | SFX and music bed from code, mix | `mix.wav` matches the picture length |
| 4 Finish | Captions, final render, automatic checks, one audit | Checks pass; temporary frames deleted |
| 5 Publish kit | `publish.md` and 3 covers (bold, minimal, question) | Files delivered; never upload or post |

- End each phase by writing `HANDOFF.md` in the project folder, under 40 lines: goal and approved look, what is done with file paths, locked timings and key frame numbers, exact build and render commands, known problems, next phase and its first step.
- When the phase is done, start the next one yourself in a fresh session (`start_session`, initiation "user_asked", context "fresh"). Its brief: read `HANDOFF.md` and run phase N. Use a card only if the app refuses.
- A request for a single shot or a small fix needs no phases. Do it in the current session.
- Never stall. Run long renders in the background and resume a dead one from its finished chunks. If only the user can clear a blocker, say why it stopped, what is done and the exact step to resume, and write the same under `## Stopped` in `HANDOFF.md`.

### Save tokens

- Read this file, `HANDOFF.md` and the files the phase needs. Leave the other guides, the catalogue and finished shots' source closed. Find a function by search, then read only those lines.
- Numbers before pictures: check frame count, size, duration, loudness and frame-to-frame change by script first.
- View few images: one sheet of up to 4 frames, at most 1200 px wide. For longer jobs, have a small viewer agent on a cheaper model look at it and answer in under 150 words.
- One final audit, at medium effort, never max.
- Edit files in place, never rewrite them whole. Send build and render logs to a file and read the tail only on failure.
- Put related edits, build and proof in one command.

### Storytelling

For story shorts: 55 to 70 seconds, about 3.7 words a second, English, one steady narrator, present tense, concrete details. Facts and jokes must be true and sourced.

1. **Hook:** the absurd true fact in one line.
2. **Setting:** year, place, pride.
3. **Action:** 3 or 4 beats, each bigger than the last.
4. **Snap:** the moment it breaks.
5. **Deadpan double line:** "Luckily ... / Unluckily ...".
6. **Explanation:** one science idea through an everyday analogy.
7. **Consequence:** the rule or legacy it created.
8. **Callback twist:** a short ironic ending on the last word.

Never narrate what the viewer already sees. Each visual reaction lands 0 to 3 frames before its word. If the user supplies a finished story or voice-over, keep it as it is and use this list only to choose the shots.

### Sound made from code

- Create every sound effect and music bed programmatically. No stock libraries, downloaded tracks or AI-generated audio unless the user asks.
- Synthesise in C++: a small program per project (`audio/sound.cpp`) writes 48 kHz WAV stems, `sfx.wav` and `music.wav`, with fixed random seeds so they can be remade exactly.
- Use HyperFrames to place those files on the timeline with the voice, captions and scenes. It plays and mixes sound files, so make the WAVs first. For a C++ only video, mix with FFmpeg.
- Lock the picture timing first. Drive every cue from one event table built from `words.json` and the shot times.
- Shape sounds from the action: filtered noise for wind, water and whooshes; low sine drops for impacts; short resonant bursts for wood and metal; layered notes and simple percussion for the bed.
- Duck the music under the voice. Start from music +3 dB, effects -6 dB and voice unchanged against the raw stems, then set the final mix to about -14 LUFS with peaks below -1 dB.
- Check length, clipping, loudness and cue times by script. Say plainly that you have not listened by ear.

## Find a look

Run `python3 scripts/styles.py` from this skill folder with one command below. Stop as soon as the request is answered. Leave the catalogue, viewer, media and other guides closed.

- **Number, exact name or viewer link** → `show 503` for one recipe. If the user pasted the recipe, use it directly.
- **Description** → `find "rain soaked neon reflections"` for up to three matches. Search for material, light or movement. Leave the new plot out of the query. Add `--simple` for restraint. Read just the chosen recipe with `show`.
- **Adapt it** → `code 503` identifies the entry points and what to keep or change. Use `extract 503 ./study` for an editable copy. Stop there for a source handoff. When editing, inspect the indicated functions first.
- **See movement** → `sample 503 ./reference.mp4`. The full package has every clip. For alternatives, filters and builds, see [style commands](references/atlas.md).

Substitute the chosen ID. Carry the technique to the new subject. Preserve the user's story and timing.

## Make or revise a film

Follow the [production and independent review workflow](references/filmmaking.md). Start at the requested stage. Prove the hardest beat in motion, keep approved work intact and verify the final encode. Keep to the speed and review limits in the user rules above.

## Clean up after every final render

User rule. Temporary frames are large, often 1 GB or more a shot.

1. Check the finished video first: frame count, size, duration and sound. If the check fails, keep the frames and fix the problem.
2. Then delete the temporary frames in the `scratch` folder of that shot, whatever its style: raw frame chunks (`chunks-*`), `.rgb` and `.part` files, and proof stills and previews.
3. Keep the finished video, the source code, build and render scripts, the voice-over and any reference image the user was given a link to.
4. Look at what a folder holds before deleting. Remove only files this work created, never the user's own.
5. Make each shot's render script delete its own frames after a passed check, and tell the user how much space was freed.
