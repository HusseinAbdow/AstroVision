
from pathlib import Path
import json
import cv2
import numpy as np


from input_image import load_image
def calculate_clipping(image):
    total = image.size

    black_pixels = np.count_nonzero(image == 0)
    white_pixels = np.count_nonzero(image == 255)

    black_ratio = black_pixels / total * 100
    white_ratio = white_pixels / total * 100

    return {
        "black_pixels_percent": black_ratio,
        "white_pixels_percent": white_ratio
    }

files = [
   "AstroVision/data/raw/hst-foc-1024-1024.fits",
    "AstroVision/data/raw/hst-nicmos.fits"
]

settings = {
    "A": (0.5, 99.9),
    "B": (1.0, 99.0)
}

output_dir = Path("results/wp1")
output_dir.mkdir(parents=True, exist_ok=True)

results = {}

for file in files:
    filename = Path(file).stem
    results[filename] = {}

    for setting_name, (lower, upper) in settings.items():

        image, metadata = load_image(
            file,
            lower=lower,
            upper=upper,
            max_side=1024
        )
        clipping = calculate_clipping(image)

        print("Kırpılma oranları:", clipping)
        output_path = output_dir / f"{filename}_{setting_name}.png"
        cv2.imwrite(str(output_path), image)

        stats = {
            "min": int(image.min()),
            "max": int(image.max()),
            "mean": float(image.mean()),
            "std": float(image.std())
        }

        results[filename][setting_name] = {
            "metadata": metadata,
            "statistics": stats,
            "clipping": clipping
        }

        print(f"\n{filename} - Setting {setting_name}")
        print("Metadata:", metadata)
        print("Statistics:", stats)

with open(output_dir / "comparison.json", "w") as f:
    json.dump(results, f, indent=4)

print("\nKarşılaştırma tamamlandı.")

