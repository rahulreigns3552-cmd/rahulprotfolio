from __future__ import annotations

import math
import sys
from pathlib import Path

from PIL import Image


ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / "public" / "assets"
SOURCES = {
    "automation-instagram.png": "automation-instagram.gif",
    "automation-youtube.png": "automation-youtube.gif",
    "automation-content.png": "automation-content.gif",
    "automation-leads.png": "automation-leads.gif",
}
SIZE = 400
FPS = 8
FRAMES = 24


def make_loop(source: Path, destination: Path) -> None:
    original = Image.open(source).convert("RGB")
    rendered: list[Image.Image] = []

    for frame in range(FRAMES):
        phase = 2 * math.pi * frame / FRAMES
        scale = 1.035 + 0.018 * math.sin(phase)
        scaled_size = round(SIZE * scale)
        image = original.resize((scaled_size, scaled_size), Image.Resampling.LANCZOS)
        overflow = scaled_size - SIZE
        x = round(overflow * (0.5 + 0.22 * math.sin(phase)))
        y = round(overflow * (0.5 + 0.18 * math.cos(phase)))
        rendered.append(image.crop((x, y, x + SIZE, y + SIZE)))

    rendered[0].save(
        destination,
        save_all=True,
        append_images=rendered[1:],
        duration=round(1000 / FPS),
        loop=0,
        optimize=True,
        disposal=2,
    )


def main() -> None:
    requested = set(sys.argv[1:])
    jobs = {
        source_name: destination_name
        for source_name, destination_name in SOURCES.items()
        if not requested or source_name in requested
    }
    for source_name, destination_name in jobs.items():
        make_loop(ASSETS / source_name, ASSETS / destination_name)


if __name__ == "__main__":
    main()
