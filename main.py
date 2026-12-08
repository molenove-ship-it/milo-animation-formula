"""Scene-Locked: The Milo Animation Formula.

Writes the formula entry for the make.fun bounty
"Scene-Locked: The Milo Animation Formula" to /output/entry.txt.
The entry is a fixed, deterministic string: no input, no network,
no randomness. A built-in gate check refuses to write an entry
that would fail the competition gate (UTF-8 text, 1-1000 chars,
not only whitespace).
"""

import os

ENTRY = (
    "SCENE-LOCKED MILO FORMULA\n"
    "LOCK (verbatim every scene): Milo, small orange tabby, round "
    "face, big amber eyes, white chest patch, kinked short tail, "
    "tiny red scarf; 3D fur, same proportions.\n"
    "TEMPLATE: [LOCK]+[ACTION]+[CAMERA]+[LIGHT]+[SOUND], 24fps "
    "16:9 cinematic shallow depth. NEG: extra cats, fur change, "
    "text, warped paws.\n"
    "SCENES: 1 Rainy street: Milo under awning, dolly-in, cold "
    "blue rain. 2 Alley puddle: low angle, reflection. 3 The "
    "lantern: close-up, Milo finds paper lantern, hum starts. 4 "
    "Lighting it: warm glow spreads, rain eases. 5 Home: wide "
    "shot, Milo carries glowing lantern, rain stops.\n"
    "SOUND: rain -18 LUFS all scenes; lantern hum 220Hz sine "
    "from scene 3, never stops; piano 72 BPM same motif; no "
    "dialogue, soft meows only.\n"
    "TOOLS: Midjourney v6 char sheet --cref seed 42 -> Kling "
    "2.1, 5s clips, motion 5 -> Topaz 4K -> DaVinci: teal "
    "shadows / amber highlights, 'Rain Glow' LUT. QC: "
    "freeze-frame vs char sheet; drift = re-roll that shot same "
    "seed, never change the lock."
)

OUTPUT_PATH = "/output/entry.txt"


def gate_check(text):
    """Mirror of the competition gate: 1-1000 UTF-8 chars, not blank."""
    encoded = text.encode("utf-8")
    if not 1 <= len(text) <= 1000:
        raise ValueError(
            "entry is %d characters, gate requires 1-1000" % len(text)
        )
    if not text.strip():
        raise ValueError("entry is only whitespace")
    if text != encoded.decode("utf-8"):
        raise ValueError("entry is not valid UTF-8")
    return True


def main():
    gate_check(ENTRY)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)
    # Round-trip check: the scoring sandbox is read-only where the
    # script lives, so confirm the write actually landed verbatim.
    with open(OUTPUT_PATH, "r", encoding="utf-8", newline="") as handle:
        written = handle.read()
    if written != ENTRY:
        raise ValueError(
            "round-trip check failed: /output/entry.txt differs from ENTRY"
        )
    print(ENTRY)


if __name__ == "__main__":
    main()
