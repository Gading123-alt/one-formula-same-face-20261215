"""One Formula, Same Face — a reusable AI image recipe.

One verbatim face block for Mara, pasted unchanged into every prompt,
plus a locked style/light block and named slots with defaults. Only the
slots change between scenes; the lock words never do.
"""

import os

FACE = (
    "MARA|oval face|wide hazel eyes|L brow up|"
    "mole 1cm under R eye|chipped tooth|black bob"
)

ENTRY = f"""TEMPLATE: {FACE}+[SCENE=rainy alley][POSE=3/4 chin down][WARDROBE=rust trench][CAMERA=50mm waist-up]
STYLE+LIGHT: 35mm grain; teal #1F4E4A, amber #D9A441, bone #E8E0D0; key cam-left 45deg 3200K, fill 5600K 1:4, rim back-right.
Seed 4217 locked, 4:5; neg: new face, plastic skin, extra fingers, text.
3 SCENES, lock verbatim:
1) {FACE}, rainy alley, trench
2) {FACE}, night train, sweater
3) {FACE}, dawn rooftop, black coat
CHECK (fail=regen): mole 1cm under R eye? L brow up? key cam-left 3200K? palette 3 hex only? pores+grain? 5 fingers/hand?
FIX DRIFT: face first, raise char-ref weight, reset POSE/CAMERA, keep seed; edit slots, never lock; recast=swap block."""


def main() -> None:
    # Gate guard: the bounty accepts 1-1000 characters.
    assert 1 <= len(ENTRY) <= 1000, len(ENTRY)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
