# Code to Video (C++)

A Claude skill that makes animated films from code. Claude writes C++ that draws every frame, then turns the frames into a video. There is no video footage and no AI image generation.

It comes with **630 visual styles**, from film noir to claymation. This version is tuned for vertical story shorts, fast production and low token use.

![A style from the library: Baleen waterfalls, number 408](library/stills/408.webp)

*Style 408, Baleen waterfalls, from the included library.*

## What you can make

- Story shorts for YouTube Shorts and TikTok (9:16, 55 to 70 seconds)
- Single hero shots to drop into another edit
- Widescreen scenes, explainers and product shots

## Install

You need [Claude Code](https://claude.com/claude-code), Python 3, FFmpeg and a C++20 compiler (clang or g++).

```bash
git clone https://github.com/pastoral/code-to-video-cpp.git ~/.claude/skills/code-to-video-cpp
```

Start a new Claude Code session, and the skill is ready. For films with captions and many scenes, also install [HyperFrames](https://www.npmjs.com/package/hyperframes), which needs Node.js.

**On Windows**

- LLVM-MinGW works as the compiler: `winget install MartinStorsjo.LLVM-MinGW.UCRT`
- Set `PYTHONUTF8=1` before you run the style commands, and type `python` if `python3` is not found.
- The library's programs write raw video to standard output, so Windows must be told to treat it as binary. Claude can add that line.

## Quick start

Type any of these in Claude Code:

> Use /code-to-video-cpp to make a 60-second short about the Great Emu War.

> Use /code-to-video-cpp. Make a 9-second vertical shot of a ship in a storm, in style 408.

> Use /code-to-video-cpp to suggest three styles for a ghost story.

## Guides

| Guide | What it covers |
|---|---|
| [Workflow](docs/WORKFLOW.md) ([PDF](docs/WORKFLOW.pdf)) | Every step from idea to finished video, with how stories and scenes are made |
| [Styles list](docs/STYLES.md) | All 630 styles, grouped by the kind of story they suit |
| [Style commands](references/atlas.md) | Searching the library from the command line |
| [SKILL.md](SKILL.md) | The rules Claude follows |

## How it works, in short

1. **Story and voice:** you approve a script and supply the voice-over.
2. **Shots:** Claude builds the main shots in C++ and shows you a test first.
3. **Sound:** effects and music are made from code too.
4. **Finish:** captions, final render and checks.
5. **Publish kit:** titles, descriptions and three covers. You do the uploading.

## What to expect

- **Render time:** on one Windows desktop PC, two vertical 1080×1920 shots of 7 and 9 seconds took about 2 and 5 minutes. Heavier styles take longer.
- **Disk space:** a shot can need over 1 GB of temporary frames. They are deleted after the final render passes its check.
- **Checking:** Claude checks frames, timing and loudness, but it cannot watch or listen as you do. Always play the video once yourself.
- **Previews:** the library has a still picture for every style, but only two moving previews (113 and 503).

## Credits and licence

Based on [cpp-3d-styles](https://github.com/petergpt/cpp-3d-styles) by petergpt and contributors, who made the styles, source code and production guides. This version adds the user rules, the workflow and the styles list.

Released under the [MIT licence](LICENSE).
