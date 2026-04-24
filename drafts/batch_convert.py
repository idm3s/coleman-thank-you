"""Batch-convert all weekend HEICs to JPGs, baking EXIF rotation into pixels."""
import subprocess
from pathlib import Path
from PIL import Image, ImageOps

dl = Path.home() / "Downloads"
out = Path.home() / "Desktop/Coleman-Thank-You/media"
out.mkdir(parents=True, exist_ok=True)

already = {p.stem for p in out.glob("*.jpg")}
candidates = sorted(
    p for p in dl.glob("IMG_*.HEIC")
    if 6755 <= int(p.stem.split("_")[1]) <= 6858
    and p.stem not in already
)

for src in candidates:
    dst = out / f"{src.stem}.jpg"
    subprocess.run(
        ["sips", "-s", "format", "jpeg", str(src), "--out", str(dst)],
        capture_output=True, check=True,
    )
    img = ImageOps.exif_transpose(Image.open(dst))
    img.save(dst, "JPEG", quality=88)
    print(f"OK: {src.stem}.jpg ({dst.stat().st_size // 1024} KB)")

print(f"\nTotal JPGs in media folder: {len(list(out.glob('*.jpg')))}")
