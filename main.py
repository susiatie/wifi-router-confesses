"""The Wi-Fi router confesses, one line for /output/entry.txt.

It has kept this secret for three firmware updates.
Mark's photos are safe. His rank is another matter.
"""

from pathlib import Path

CONFESSION = (
    "Mark, I throttled your ranked matches at 11:47 p.m. because your "
    "phone was uploading 4,000 photos in 4K; the lag was me, protecting "
    "the house."
)


def main():
    out = Path("/output")
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(CONFESSION, encoding="utf-8")


if __name__ == "__main__":
    main()
