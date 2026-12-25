# Workflow: from idea to finished video

This guide shows how to make a vertical story short with the **code-to-video-cpp** skill. Claude does the building. You choose the story, approve the script and look, and give the voice.

## The whole process at a glance

| Phase | What Claude does | What you do | You get |
|---|---|---|---|
| 1. Story and voice | Finds true facts, writes the script, times each word | Pick the topic, approve the script, record the voice | `SCRIPT.md`, voice file, word timings |
| 2. Shots | Plans the scenes, builds and tests them | Pick the style, approve the first test shot | A preview with locked timing |
| 3. Sound | Makes effects and music from code, mixes them | Listen once | `mix.wav` |
| 4. Finish | Adds captions, renders, checks, cleans up | Watch the video with sound | The final MP4 |
| 5. Publish kit | Writes titles and descriptions, makes 3 covers | Upload it yourself | `publish.md` and covers |

Each phase ends with a short note called `HANDOFF.md`. The next phase starts in a fresh session that reads only that note, which saves tokens.

**Only need one shot?** Skip the phases. Ask for the shot, its length and its style, and Claude makes it in one session.

## Step 1: Start

Open your project folder in Claude Code and say what you want:

> Use /code-to-video-cpp to make a 60-second vertical short about the Great Emu War.

Already have a story or a voice-over? Attach the files. Claude keeps them as they are and plans the shots around them.

## Step 2: Build the storyline

The best topics are true, surprising and easy to see. Something should visibly go wrong, and one simple idea should explain why.

Every story follows eight beats:

| Beat | Its job | Example: the Great Emu War, Australia, 1932 |
|---|---|---|
| 1. Hook | The absurd fact in one line | "In 1932, Australia sent soldiers to fight birds." |
| 2. Setting | Year, place, pride | Farmers in Western Australia, wheat fields, thousands of hungry emus |
| 3. Action | 3 or 4 beats, each bigger | Machine guns arrive. The emus scatter. The soldiers try again. |
| 4. Snap | The moment it breaks | The army goes home. The emus stay. |
| 5. Deadpan double line | "Luckily ... / Unluckily ..." | "Luckily, the soldiers were unharmed. Unluckily, so were most of the emus." |
| 6. Explanation | One idea, one everyday comparison | Small running groups are hard to hit, like chasing spilled marbles |
| 7. Consequence | What changed afterwards | The government refused to send soldiers again and paid a bounty for each emu instead |
| 8. Callback twist | A short ironic ending | "The emus never signed a peace treaty." |

This is an example outline. Claude checks each fact and lists its sources before it writes the real script.

**Good script habits**

- 55 to 70 seconds, at about 3.7 words a second. That is roughly 200 to 260 words.
- Present tense, one steady narrator, concrete details.
- Never say what the viewer can already see.

## Step 3: Record the voice

Record the approved script, or use a voice tool you like. Save it as `voice/voice.wav` or `voice/voice.mp3`. Claude then makes `voice/words.json`, a list of when each word is spoken. Every picture and sound is timed to that list.

## Step 4: Choose a style

Open the [styles list](STYLES.md), find your kind of story, and note a style number. Or ask:

> Suggest three styles for this story.

Style 408 was made with a whale in the ocean, for example, but its water, sky and light can carry a shipwreck. Claude takes the technique and leaves the original subject behind.

**Test one shot first.** Choose the hardest one. If you don't like the look, changing it now costs one shot instead of a whole film.

## Step 5: Turn the story into scenes

Claude splits the voice-over into scenes and decides four things for each one:

1. **What must the viewer understand?** One idea per scene.
2. **What moves?** The action lands just before its word, by up to 3 frames.
3. **Where is the camera?** Start close and pull back for a surprise. Push in for tension. Hard cuts for big jumps.
4. **How is it made?** C++ or HyperFrames.

| Use C++ for | Use HyperFrames for |
|---|---|
| Hero shots: the hook, the snap, the big reveal | Captions and titles |
| Water, smoke, light, crowds, detailed objects | Maps, charts and simple diagrams |
| A look you can't get another way | Joining scenes, voice and sound |

A scene plan looks like this:

| Time | Voice | Picture | Camera | Made with |
|---|---|---|---|---|
| 0:00 to 0:04 | "Australia sent soldiers to fight birds." | One emu stares at a soldier | Slow push in | C++ |
| 0:04 to 0:09 | "Western Australia, 1932." | Map, then wheat fields | Glide down | HyperFrames |
| 0:09 to 0:15 | "The machine guns arrive." | The emus scatter | Whip across | C++ |

## Step 6: Build and preview

For each C++ shot, Claude:

1. Looks up the style's recipe and copies its source.
2. Builds your subject with the same materials and light.
3. Draws a few still frames to check the picture.
4. Draws a small, quick preview to check the motion.
5. Fixes only what a viewer would notice.

The ship, room or character built for one shot is reused in the next, so later shots look the same and are quicker to make.

## Step 7: Make the sound

Once the picture timing is locked, a small C++ program creates the effects and music as sound files. Wind and water come from shaped noise, impacts from low tones, and the music bed from simple layered notes. HyperFrames or FFmpeg then mixes them under the voice.

No stock music or AI audio is used unless you ask for it.

## Step 8: Render and check

Claude renders the full-size video in the background. Keep the computer awake. If the render stops, it continues from the finished parts.

Claude then checks the length, size, number of frames, motion and loudness, and deletes the temporary frames. **Play the finished video once with sound.** Claude cannot watch or listen the way you can.

## Step 9: Ask for changes

Say what bothers you in plain words, with the time if you can:

- "The storm at 0:12 is too dark."
- "I don't like this style. Show me something warmer."
- "Cut faster in the first five seconds."

Claude changes only that part and renders it again.

## Step 10: Publish

You get titles, descriptions, hashtags and three covers: one bold, one minimal and one that asks a question. Claude never uploads or posts anything. That step is yours.

## What your project folder looks like

| File or folder | What it holds |
|---|---|
| `SCRIPT.md` | Facts, sources and the approved script |
| `HANDOFF.md` | The note between phases |
| `voice/` | Your voice-over and the word timings |
| `shots/` | The C++ code for each shot |
| `audio/` | The sound program and the finished mix |
| `hyperframes/` | Captions, maps and the full timeline |
| `renders/` | Finished videos |
| `publish.md` | Titles, descriptions and hashtags |

## If something goes wrong

| Problem | What to do |
|---|---|
| The render stopped | Say "resume the render" |
| You don't like the look | Name a style number, or describe the mood you want |
| It takes too long | Ask for a smaller preview, or fewer C++ shots |
| It uses too many tokens | Work one phase at a time, and ask for changes in one message |
| A new session has lost the thread | Say "read HANDOFF.md and continue" |
