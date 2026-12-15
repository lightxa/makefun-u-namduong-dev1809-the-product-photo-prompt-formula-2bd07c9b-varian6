"""The 7 A.M. Hero: a lifestyle product-photo prompt formula.

Swap only the bracketed nouns; every photographic decision stays pinned.
"""
import os

ENTRY = (
    "THE 7 A.M. HERO - swap two nouns, sell the morning, not the object.\n"
    "FORMULA: [PRODUCT] in use on [SURFACE], one cropped hand holding it, "
    "morning window light from left at 45°, soft shadow right, warm blurred "
    "room behind, eye-level 50mm lens at f/2.8, product fills 70% of 4:5 "
    "frame, true colour, crisp label, photorealistic studio-quality "
    "e-commerce photo. No: extra fingers, warped text, props over label, "
    "clutter, filters.\n"
    "EXAMPLE: matte sage travel mug on oak breakfast table, cropped hand "
    "holding it, same 45° left window light, soft shadow right, blurred "
    "warm kitchen, eye-level 50mm f/2.8, mug fills 70% of 4:5 frame, "
    "crisp label, photorealistic.\n"
    "REJECT if label unreadable at thumbnail size; regenerate, never "
    "upscale blur."
)


def validate(text):
    assert 1 <= len(text) <= 780, len(text)
    assert len(text.split()) < 120, len(text.split())
    assert text.strip()
    for slot in ("[PRODUCT]", "[SURFACE]"):
        assert slot in text
    for pinned in ("45°", "50mm", "f/2.8", "70%", "4:5", "eye-level"):
        assert pinned in text
    assert "EXAMPLE:" in text and "REJECT" in text


def main():
    validate(ENTRY)
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
    except OSError:
        path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
