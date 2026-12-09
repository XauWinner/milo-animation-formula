#!/usr/bin/env python3
"""Milo Animation Formula entry writer.

Writes the scene-locked formula for AI animation video of
"Milo the Orange Cat and the Rain Lantern" to /output/entry.txt.

Sealed gate: UTF-8 text, 1-1000 characters, not only whitespace.
Deterministic: the entry text is a fixed constant; two runs produce
byte-identical output.
"""

import os
import sys

ENTRY = (
    "MILO FORMULA - run scene by scene; change nothing locked.\n"
    "CHARACTER LOCK (paste verbatim into every scene prompt): "
    "\"Milo, stocky ginger tabby, amber eyes, white chest patch, "
    "pink nose, tail tip bent left.\" Seed 7, character reference ON, "
    "same model.\n"
    "WORKFLOW: 1) Lock Milo block + seed 7. 2) Generate 4 scenes, "
    "16:9, 24 fps, 4 s each, Runway Gen-4, motion 5, push-in only. "
    "3) Topaz 2x, DaVinci teal-amber LUT. 4) Reject any shot where eyes, "
    "patch or tail tip differ; regenerate, seed 7.\n"
    "SCENES: S1 rainy street, Milo under awning, cold blue, rain "
    "streaks. S2 Milo follows lantern light down the alley. "
    "S3 Milo lifts the lantern, warm amber glow floods his face. "
    "S4 lantern lit, Milo curled beside it, rain soft.\n"
    "SOUND LOCK: same rain loop -18 dB + lantern hum 120 Hz drone "
    "-24dB + piano 70bpm -12dB in every scene; no dialogue, no new "
    "instruments.\n"
    "LOOK LOCK: teal-blue shadows, amber highlights, 35 mm, shallow "
    "depth, slow push-in only. FORMULA per scene: "
    "[LOCK]+[action]+[light]+[camera]+[sound]."
)

MAX_CHARS = 1000


def main() -> int:
    text = ENTRY
    # Guard: enforce the sealed gate before writing anything.
    if not text or not text.strip():
        print("guard: entry is empty or whitespace only", file=sys.stderr)
        return 1
    if len(text) > MAX_CHARS:
        print(
            f"guard: entry is {len(text)} chars, over the "
            f"{MAX_CHARS}-char cap",
            file=sys.stderr,
        )
        return 1
    out_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    print(f"wrote {len(text)} chars to {out_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
