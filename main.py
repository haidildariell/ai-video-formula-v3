"""Best AI Video Formula for Animation — v3 entry.

Writes the formula text to /output/entry.txt.
Stdlib only. No network, no dynamic code.
"""

import os

FORMULA_TEXT = (
    'Template: "Pixar-style 3D, Milo [ACTION], [LIGHT], 9:16, 24fps, seed 7777 --no morph".\n'
    "Sheet: Milo = small orange tabby, big green eyes, blue knitted scarf. "
    "Midjourney v6.1, seed 7777, ref image every scene.\n"
    "Flow: 1) sheet 2) Runway Gen-3 Alpha img-to-video, ref + seed 7777, 4s clips "
    "3) CapCut 11.5 stitch 4) ElevenLabs Brian, stability 45, similarity 75; "
    "rain SFX; piano 72 BPM.\n"
    "Character lock: sheet + seed 7777 + ref every scene; reject clips whose "
    "first frame drifts from the sheet.\n"
    "Sound lock: one voice Brian for meow + narration; SFX soft rain only; "
    "piano 72 BPM under voice, -14 LUFS.\n"
    "Quality lock: 1080x1920, Pixar-style 3D, motion 5, static camera, "
    "no morph, soft warm light.\n"
    'S1: "Milo walks alone in gentle rain, lantern unlit, muted blue".\n'
    'S2: "Milo watches the lantern glow warm gold, rain turns to sparkles".\n'
    'S3: "Milo shares the light with friends under one big umbrella, golden glow".\n'
    "Repeat: change only ACTION and LIGHT; never sheet, seed, ref, voice, style."
)

MAX_CHARS = 1000
OUTPUT_PATH = "/output/entry.txt"


def get_formula():
    """Return the exact entry text."""
    return FORMULA_TEXT


def validate(text):
    """Enforce the gate: 1-1000 chars of non-blank UTF-8 text."""
    if not text.strip():
        raise ValueError("entry must not be blank")
    if len(text) > MAX_CHARS:
        raise ValueError("entry is %d chars, over the %d cap" % (len(text), MAX_CHARS))
    return text


def write_entry(path, text):
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text)


def emit(path):
    """Validate the formula and write it to path; return its length."""
    text = validate(get_formula())
    write_entry(path, text)
    return len(text)


def main():
    count = emit(OUTPUT_PATH)
    print("wrote %d chars to %s" % (count, OUTPUT_PATH))


if __name__ == "__main__":
    main()
