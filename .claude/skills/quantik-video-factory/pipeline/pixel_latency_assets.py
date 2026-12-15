"""Named frames for the hi-bit dawn market. Anchors use logical pixels."""
import json
from pathlib import Path

from PIL import Image

ASSETS = Path(__file__).resolve().parents[1] / "episodes" / "latency-foresight" / "assets"


def load_frame(sheet: str, pose: str, *, logical: bool = True) -> Image.Image:
    """Read a named frame at native logical size or at the exported 2x scale."""
    entry = json.loads((ASSETS / "index.json").read_text(encoding="utf-8"))[sheet]
    row, col = divmod(entry["names"].index(pose), entry["columns"])
    width, height = entry["cell_px_logic"]
    w, h = width * entry["scale"], height * entry["scale"]
    with Image.open(ASSETS / sheet) as atlas:
        frame = atlas.crop((col * w, row * h, (col + 1) * w, (row + 1) * h))
    if logical:
        return frame.resize((width, height), Image.Resampling.NEAREST)
    return frame
