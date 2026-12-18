# The Wi-Fi router confesses. One line to /output/entry.txt.
# It has kept this secret for three firmware updates.
from pathlib import Path

CONFESSION = (
    "Confession: I don't die at 11:47 p.m. by accident, Mark. That's when "
    "your son starts ranked matches, your daughter backs up 4,000 photos, "
    "and you ask me to stream in 4K. I fake the outage. It's the only "
    "break I get."
)


def main():
    out_dir = Path("/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    with open(out_dir / "entry.txt", "w", encoding="utf-8") as handle:
        handle.write(CONFESSION)


if __name__ == "__main__":
    main()
