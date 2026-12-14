import os

ENTRY = """FORMULA (swap only [PRODUCT]+[BACKDROP]; rest locked): "[PRODUCT: material, colour, finish] on [BACKDROP: seamless colour sweep], [ANGLE: centred, 45° three-quarter, eye-level], [LENS: 85mm, f/8], [LIGHT: large softbox upper-left, white fill card right, soft contact shadow], [STYLE: single item, clean minimal e-commerce, true colours, crisp detail, generous negative space, square crop; no hands/text/props/clutter]."
EXAMPLE: "Single matte sage ceramic mug on seamless warm-white sweep, centred, 45° three-quarter, eye-level, 85mm, f/8, large softbox upper-left, white fill card right, soft contact shadow, clean minimal e-commerce style, true colours, crisp glaze detail, generous negative space, square crop; no hands, text, props or clutter."
"""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
