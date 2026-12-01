"""Import reviewed real WPF captures produced by PhotoBackup --self-test on Windows."""
import argparse
from pathlib import Path
from PIL import Image

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("captures", type=Path)
args = parser.parse_args()
assets = Path(__file__).resolve().parents[1] / "docs/assets"
locales = ("en-US", "ca-ES", "es-ES", "fr-FR", "pt-BR")
inputs = [(args.captures / f"{locale}-{view}.png", assets / f"{target}-{locale}.webp")
          for locale in locales for view, target in (("House", "house"), ("Photos", "photos"))]
missing = [str(source) for source, _ in inputs if not source.is_file()]
if missing:
    raise SystemExit("Missing captures: " + ", ".join(missing))
# Decode and validate the entire batch before replacing any existing screenshots.
images = []
for source, target in inputs:
    with Image.open(source) as image:
        image.load()
        if image.width < 400 or image.height < 200:
            raise SystemExit(f"Unexpected capture dimensions: {source}")
        images.append((image.convert("RGB"), target))
# Keep existing README hero URLs current with the gallery now used by the main
# window. The separate illustration crop still comes from its native stage render.
galleries = {target.name.removeprefix("photos-"): image for image, target in images if target.name.startswith("photos-")}
for image, target in images:
    hero = galleries[target.name.removeprefix("house-")] if target.name.startswith("house-") else image
    hero.save(target, "WEBP", quality=92, method=6)
    if target.name == "house-en-US.webp":
        scene_height = round(image.width * 438 / 672)
        scene = image.crop((0, 0, image.width, scene_height)).resize((467, 305), Image.Resampling.LANCZOS)
        scene.save(assets / "theme-house.webp", "WEBP", quality=92, method=6)
print(f"Imported {len(images)} real WPF captures.")
