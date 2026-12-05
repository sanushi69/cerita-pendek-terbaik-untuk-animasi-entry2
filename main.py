#!/usr/bin/env python3
"""Entry for 'Cerita Pendek Terbaik untuk Animasi AI' (entry 2, total reset).

Writes one short story (at most 1000 characters) to /output/entry.txt.
"""

import os

STORY = (
    "Setiap sore di peron stasiun, Dimas memainkan gitarnya yang senarnya tinggal lima. "
    "Di ujung peron, seorang gadis kecil selalu duduk dengan telapak tangan menempel di lantai, mata terpejam. "
    "Dimas mengira ia tidur, sampai suatu hari ia berhenti bermain dan gadis itu membuka mata, kecewa. "
    "Ia tidak mendengar apa-apa. Ia merasakan. "
    "Sejak itu Dimas memainkan nada-nada rendah, yang membuat lantai bergetar pelan di bawah telapaknya. "
    "Ia memainkan lagu tentang kereta yang datang, tentang pintu yang terbuka, tentang seseorang yang pulang. "
    "Sore itu, ketika ia memainkan nada paling rendah yang bisa dibuat gitarnya, gadis itu berdiri. "
    "Ia mengangkat kedua tangan, menggerakkannya perlahan mengikuti getaran, dan menari di antara orang-orang yang bergegas naik kereta. "
    "Dimas terus bermain, dan untuk pertama kalinya, ia tidak peduli siapa yang mendengar."
)


def main() -> None:
    text = STORY.strip()
    assert 1 <= len(text) <= 1000, f"story length {len(text)} out of range"
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(text)
    # Read it back and verify what the grader will see.
    with open(out_path, encoding="utf-8") as f:
        written = f.read()
    assert written == text, "read-back mismatch"
    assert written.strip(), "entry must not be only whitespace"
    print(f"wrote {len(written)} characters to {out_path} (verified)")


if __name__ == "__main__":
    main()
