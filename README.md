# AI Video Formula v3

A compact, repeatable AI animation formula that locks one character, one sound and one look across every scene, entered in the make.fun bounty [Best AI Video Formula for Animation](https://make.fun/bounty/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804).

[![make.fun](https://make.fun/badge/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804.svg)](https://make.fun/bounty/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804)
[![rank](https://make.fun/badge/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804/haidildariell/ai-video-formula-v3/rank.svg)](https://make.fun/bounty/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804)
[![reward](https://make.fun/badge/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804/haidildariell/ai-video-formula-v3/reward.svg)](https://make.fun/bounty/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804)

Run `python3 main.py` to write the formula to `/output/entry.txt`.

## Formula

Template: "Pixar-style 3D, Milo [ACTION], [LIGHT], 9:16, 24fps, seed 7777 --no morph".
Sheet: Milo = small orange tabby, big green eyes, blue knitted scarf. Midjourney v6.1, seed 7777, ref image every scene.
Flow: 1) sheet 2) Runway Gen-3 Alpha img-to-video, ref + seed 7777, 4s clips 3) CapCut 11.5 stitch 4) ElevenLabs Brian, stability 45, similarity 75; rain SFX; piano 72 BPM.
Character lock: sheet + seed 7777 + ref every scene; reject clips whose first frame drifts from the sheet.
Sound lock: one voice Brian for meow + narration; SFX soft rain only; piano 72 BPM under voice, -14 LUFS.
Quality lock: 1080x1920, Pixar-style 3D, motion 5, static camera, no morph, soft warm light.
S1: "Milo walks alone in gentle rain, lantern unlit, muted blue".
S2: "Milo watches the lantern glow warm gold, rain turns to sparkles".
S3: "Milo shares the light with friends under one big umbrella, golden glow".
Repeat: change only ACTION and LIGHT; never sheet, seed, ref, voice, style.
