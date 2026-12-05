#!/usr/bin/env python3
"""Cerita Pendek Terbaik untuk Animasi AI — "Bintang di Toples".

Writes one original Indonesian micro-story (<= 1000 UTF-8 characters) to
/output/entry.txt. Pure Python standard library only.
"""

import os

STORY = (
    "Senja di sawah belakang rumah, Nara melihat sesuatu jatuh dari langit "
    "\u2014 pluk! \u2014 ke lumpur di antara padi. Sebuah bintang kecil, sebesar "
    "kunang-kunang raksasa, hangat dan berdenyut pelan di telapak tangannya. "
    "Ia menyembunyikannya di toples selai, memberinya makan cahaya bulan dan "
    "dongeng sebelum tidur. Setiap malam bintang itu makin terang dan "
    "berdengung pelan, seperti lebah yang bahagia. Sampai suatu pagi dengung "
    "itu berhenti dan cahayanya meredup. \"Kamu rindu langit, ya?\" bisik Nara, "
    "menahan air mata. Malam itu, di tepi pantai, ia membuka tutup toples. "
    "Bintang itu melayang naik, berputar sekali mengelilingi kepalanya, lalu "
    "terbang menyatu dengan langit \u2014 dan langit mendadak terasa lebih "
    "terang. Sejak itu, setiap malam ada satu bintang yang berkedip dua kali, "
    "seperti berkata: terima kasih. Nara selalu melambaikan tangan membalas."
)


def main():
    text = STORY.strip()
    assert 1 <= len(text) <= 1000, f"story is {len(text)} chars, must be 1-1000"
    assert text.strip(), "story must not be only whitespace"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    print(f"wrote {out_path}: {len(text)} characters")


if __name__ == "__main__":
    main()
