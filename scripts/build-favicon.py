"""Export browser and home-screen sizes of the kingfisher logo."""

from pathlib import Path
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "assets/images/profile/kingfisher-logo.png"

with Image.open(SOURCE) as source:
    if source.width != source.height:
        raise ValueError("The favicon source must be square.")
    icon = source.convert("RGB")
    icon.resize((96, 96), Image.Resampling.LANCZOS).save(ROOT / "favicon.png", optimize=True)
    icon.resize((180, 180), Image.Resampling.LANCZOS).save(ROOT / "apple-touch-icon.png", optimize=True)
    icon.save(ROOT / "favicon.ico", sizes=[(16, 16), (32, 32), (48, 48), (64, 64)])
