"""Run reproducible grayscale enhancement comparisons for WP3.

Run from the repository root with::

    python -m scripts.wp3_enhancement_experiments

The FITS reader and normalization here are intentionally local to this
experiment while WP1's loader remains unfinished.
"""

from __future__ import annotations

import json
from pathlib import Path

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt
import numpy as np
from astropy.io import fits
import cv2

from src.enhance import enhance


PROJECT_ROOT = Path(__file__).resolve().parents[1]
# Keep data and result paths relative to the repository root.
# Veri ve sonuç yollarını depo köküne göre belirle.
LOWER_PERCENTILE = 0.5
UPPER_PERCENTILE = 99.9
MAX_SIDE = 1024
METHODS = (
    ("Original", "none", {}),
    ("Gamma (0.6)", "gamma", {"gamma": 0.6}),
    ("Equalization", "equalize", {}),
    ("CLAHE (2.0, 8×8)", "clahe", {"clip_limit": 2.0, "tile_grid_size": (8, 8)}),
)
SOURCES = {
    "m16_eagle": Path("data/raw/nebulae/m16_eagle.fits"),
    "m17_omega": Path("data/raw/nebulae/m17_omega.fits"),
}


def _select_image_hdu(hdus):
    """Select the first valid SCI image HDU, or the first valid image HDU."""
    # Ignore tables and keep only two-dimensional numeric image data.
    # Tabloları atla; yalnızca iki boyutlu sayısal görüntü verilerini al.
    valid = []
    for index, hdu in enumerate(hdus):
        if not getattr(hdu, "is_image", False):
            continue
        data = hdu.data
        if (
            isinstance(data, np.ndarray)
            and data.ndim == 2
            and data.dtype.kind in "uif"
        ):
            valid.append((index, hdu, data))

    if not valid:
        raise ValueError("FITS file contains no valid 2D numeric image HDU.")

    # Prefer SCI when it exists; otherwise keep the first valid image HDU.
    # SCI varsa onu seç; yoksa ilk geçerli görüntü HDU'sunu kullan.
    return next(
        (item for item in valid if item[1].name.upper() == "SCI"), valid[0]
    )


def load_fits_uint8(path: Path) -> tuple[np.ndarray, dict]:
    """Read and normalize a FITS image using the documented WP1 defaults.

    Non-finite samples do not affect the percentile limits and become zero in
    the display image. No validity mask is inferred from zero-valued pixels.
    A constant or entirely non-finite image safely becomes all zeros.
    """
    # Read a copy so the original FITS file is never modified.
    # Kopya oku; böylece özgün FITS dosyası hiçbir zaman değişmez.
    with fits.open(path, mode="readonly", memmap=False) as hdus:
        hdu_index, hdu, hdu_data = _select_image_hdu(hdus)
        data = np.array(hdu_data, dtype=np.float64, copy=True)
        hdu_name = hdu.name

    # Use only finite samples for percentile limits; leave invalid output at zero.
    # Yüzdelik sınırları yalnızca sonlu değerlerden bul; geçersiz çıktıyı sıfır bırak.
    finite = np.isfinite(data)
    finite_values = data[finite]
    image = np.zeros(data.shape, dtype=np.uint8)
    limits = None

    if finite_values.size:
        lower, upper = np.percentile(
            finite_values, [LOWER_PERCENTILE, UPPER_PERCENTILE]
        )
        limits = [float(lower), float(upper)]
        # A constant range has no contrast to stretch, so keep the zero image.
        # Sabit aralık gerilecek kontrast sunmaz; sıfır görüntüyü koru.
        if np.isfinite(lower) and np.isfinite(upper) and upper > lower:
            scaled = np.clip((finite_values - lower) / (upper - lower), 0.0, 1.0)
            image[finite] = np.clip(np.rint(scaled * 255.0), 0, 255).astype(
                np.uint8
            )

    original_shape = tuple(int(size) for size in image.shape)
    # Match WP1's size limit while preserving the image aspect ratio.
    # Görüntü oranını koruyarak WP1'in boyut sınırına uy.
    if MAX_SIDE is not None and max(image.shape) > MAX_SIDE:
        scale = MAX_SIDE / max(image.shape)
        width = max(1, int(round(image.shape[1] * scale)))
        height = max(1, int(round(image.shape[0] * scale)))
        image = cv2.resize(image, (width, height), interpolation=cv2.INTER_AREA)

    metadata = {
        "hdu_index": int(hdu_index),
        "hdu_name": str(hdu_name),
        "original_shape": list(original_shape),
        "working_shape": [int(size) for size in image.shape],
        "limits": limits,
        "invalid_pixels": int(data.size - finite_values.size),
        "lower_percentile": LOWER_PERCENTILE,
        "upper_percentile": UPPER_PERCENTILE,
        "max_side": MAX_SIDE,
        "resize_interpolation": "cv2.INTER_AREA",
    }
    return image, metadata


def image_statistics(image: np.ndarray) -> dict[str, float]:
    """Return basic measurements using WP5's documented thresholds."""
    # Keep the dark and saturation cutoffs aligned with the shared metrics contract.
    # Koyu ve doygun piksel eşiklerini ortak ölçüm sözleşmesiyle aynı tut.
    values = image.astype(np.float64)
    total = image.size
    return {
        "mean": float(values.mean()),
        "std": float(values.std()),
        "zero_pct": float(np.count_nonzero(image == 0) * 100.0 / total),
        "dark_pct_le_15": float(np.count_nonzero(image <= 15) * 100.0 / total),
        "saturated_pct_ge_250": float(
            np.count_nonzero(image >= 250) * 100.0 / total
        ),
    }


def compare_image(source_name: str, relative_path: Path) -> dict:
    source_path = PROJECT_ROOT / relative_path
    if not source_path.is_file():
        raise FileNotFoundError(
            f"Missing FITS source: {relative_path}. Obtain the project data archive "
            "as described in data/README.md."
        )

    original, preprocessing = load_fits_uint8(source_path)
    outputs = []
    # Start every method from the same normalized source image.
    # Her yöntemi aynı normalize edilmiş kaynak görüntüden başlat.
    for title, method, parameters in METHODS:
        # Do not chain one enhancement into the next.
        # Bir iyileştirme yönteminin çıktısını diğerine girdi yapma.
        output = enhance(original.copy(), method=method, **parameters)
        outputs.append((title, output, image_statistics(output)))

    # Use fixed 256-bin counts so all method panels share the same intensity axis.
    # Tüm yöntem panellerinde aynı yoğunluk ekseni için sabit 256 bölme kullan.
    histograms = [
        np.bincount(output.ravel(), minlength=256) for _, output, _ in outputs
    ]
    shared_histogram_max = max(int(histogram.max()) for histogram in histograms)

    figure_paths = {}
    output_dir = PROJECT_ROOT / "results" / "wp3"
    output_dir.mkdir(parents=True, exist_ok=True)
    for frequency_scale in ("linear", "log"):
        figure, axes = plt.subplots(
            2,
            len(outputs),
            figsize=(16, 8),
            constrained_layout=True,
            gridspec_kw={"height_ratios": [3, 1]},
            sharex="row",
            sharey="row",
        )
        for column, ((title, output, _), histogram) in enumerate(
            zip(outputs, histograms)
        ):
            image_axis = axes[0, column]
            image_axis.imshow(
                output,
                cmap="gray",
                vmin=0,
                vmax=255,
                interpolation="nearest",
            )
            image_axis.set_title(title)
            image_axis.set_axis_off()

            histogram_axis = axes[1, column]
            histogram_axis.step(
                np.arange(256), histogram, where="mid", color="black"
            )
            histogram_axis.set_xlim(0, 255)
            # Log counts make smaller bins visible beside the large zero bin.
            # Logaritmik sayım, büyük sıfır bölmesinin yanındaki küçük bölmeleri görünür kılar.
            if frequency_scale == "log":
                histogram_axis.set_yscale("log")
                histogram_axis.set_ylim(1, max(2, int(shared_histogram_max * 1.05)))
            else:
                histogram_axis.set_ylim(0, max(1, int(shared_histogram_max * 1.05)))
            histogram_axis.set_xlabel("Grayscale intensity (0–255)")
            if column == 0:
                histogram_axis.set_ylabel(
                    "Pixel count (log scale)"
                    if frequency_scale == "log"
                    else "Pixel count"
                )
            histogram_axis.grid(axis="y", alpha=0.25)

        figure.suptitle(
            f"{source_name}: independent grayscale enhancement comparison\n"
            "Image display range: 0–255; 256-bin histograms; "
            f"shared {frequency_scale} frequency scale"
        )
        # Keep the linear figure and save the log-frequency view separately.
        # Doğrusal şekli koru ve log-frekans görünümünü ayrı kaydet.
        suffix = "comparison" if frequency_scale == "linear" else "comparison_log_histogram"
        output_path = output_dir / (
            f"wp3_{source_name}_gamma06_equalize_clahe20_{suffix}.png"
        )
        figure.savefig(output_path, dpi=150, bbox_inches="tight")
        plt.close(figure)
        figure_paths[frequency_scale] = output_path.relative_to(
            PROJECT_ROOT
        ).as_posix()

    return {
        "source": relative_path.as_posix(),
        "preprocessing": preprocessing,
        "comparison_figures": figure_paths,
        "statistics": {
            title: statistics for title, _, statistics in outputs
        },
    }


def main() -> None:
    results = {
        source_name: compare_image(source_name, relative_path)
        for source_name, relative_path in SOURCES.items()
    }
    print(json.dumps(results, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
