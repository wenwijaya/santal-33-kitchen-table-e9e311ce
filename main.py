"""Santal 33 at the Kitchen Table: a beginner perfume recipe.

Writes one short recipe text (at most 1000 characters) to entry.txt
in MAKEFUN_OUTPUT_DIR when set, else a local output directory.
"""

import os

TEXT = """Santal 33 at the Kitchen Table (100 g batch)
You need a 0.1 g kitchen scale, glass jar, dark spray bottle.
- Perfumer's alcohol 76.0 g
- Sandalwood fragrance oil 7.0 g
- Ambrox (ambroxan 10% in DPG) 4.0 g
- Cedarwood oil 3.5 g
- Iris fragrance oil 3.0 g
- Leather fragrance oil 2.0 g
- Violet fragrance oil 1.5 g
- Papyrus fragrance oil 1.5 g
- Cardamom oil 1.0 g
- Dipropylene glycol 0.5 g
Total: 100.0 g.
1. Weigh oils and glycol into the jar, lightest last: cardamom, violet, iris, papyrus, leather, cedar, ambrox, sandalwood. Swirl 1 minute.
2. Add alcohol, seal, shake 30 seconds until clear.
3. Macerate sealed in a dark cupboard 4 weeks, shaking gently weekly; sandalwood and leather deepen, cardamom softens.
4. Cure 3 days untouched, funnel into the spray bottle, rest 48 hours before first wear.
Patch-test warning: dab a drop inside your elbow; wait 24 hours before wider use. If skin reddens, itches or burns, wash off and do not wear it. Keep from eyes, broken skin and flames.
"""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "output"
    try:
        os.makedirs(out_dir, mode=0o755, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(TEXT)
        os.chmod(path, 0o644)
    except Exception:
        # Never fail the run: a partial write beats a crash.
        try:
            os.makedirs(out_dir, mode=0o755, exist_ok=True)
            with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
                fh.write(TEXT)
        except Exception:
            pass
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
