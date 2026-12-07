"""WP1 - image loading and preprocessing.

FITS, PNG and JPEG inputs are converted to a two-dimensional ``uint8``
grayscale image in the 0-255 range.  FITS data is normalized with percentile
limits; NaN/Inf pixels are excluded from the statistics and reported in the
metadata.  Source files are only ever opened in read-only mode.
"""

from __future__ import annotations

import numbers
from pathlib import Path

import cv2
import numpy as np
from astropy.io import fits

__all__ = ["load_image"]

_FITS_SUFFIXES = frozenset({".fits", ".fit", ".fts"})
_RASTER_SUFFIXES = frozenset({".png", ".jpg", ".jpeg"})
_SUPPORTED_SUFFIXES = _FITS_SUFFIXES | _RASTER_SUFFIXES


def _validate_parameters(lower, upper, max_side):
    """Validate and normalize the public keyword arguments."""
    for name, value in (("lower", lower), ("upper", upper)):
        # bool is a subclass of int, but it is not a meaningful percentile.
        if isinstance(value, bool) or not isinstance(value, numbers.Real):
            raise ValueError(f"{name} sayısal bir değer olmalı.")

    # NaN/Inf values fail this chained comparison as well.
    if not (0 <= lower < upper <= 100):
        raise ValueError(
            "lower ve upper, 0-100 arasında olmalı ve lower < upper olmalı."
        )

    if max_side is None:
        normalized_max_side = None
    else:
        if isinstance(max_side, bool) or not isinstance(max_side, numbers.Integral):
            raise ValueError("max_side pozitif bir tam sayı veya None olmalı.")
        normalized_max_side = int(max_side)
        if normalized_max_side <= 0:
            raise ValueError("max_side pozitif bir tam sayı veya None olmalı.")

    return float(lower), float(upper), normalized_max_side


def _validate_path(path):
    """Return the path and its lowercase suffix, or raise a clear error."""
    try:
        path = Path(path)
    except TypeError as exc:
        raise ValueError(f"Geçersiz dosya yolu: {path!r}") from exc

    if not path.exists():
        raise FileNotFoundError(f"Dosya bulunamadı: {path}")
    if not path.is_file():
        raise ValueError(f"Verilen yol bir dosya değil: {path}")
    if path.stat().st_size == 0:
        raise ValueError(f"Dosya boş: {path}")

    suffix = path.suffix.lower()
    if suffix not in _SUPPORTED_SUFFIXES:
        raise ValueError(
            f"Desteklenmeyen dosya formatı: {suffix or '(uzantısız)'}. "
            "Desteklenen formatlar: FITS, PNG ve JPEG."
        )

    return path, suffix


def _load_fits(path):
    """Read the most suitable valid 2D numeric image HDU from a FITS file."""
    hdu_index = None
    hdu_data = None

    try:
        # "readonly" guarantees that the source FITS file is never modified.
        with fits.open(path, mode="readonly") as hdul:
            for index, hdu in enumerate(hdul):
                data = hdu.data
                if data is None:
                    continue

                array = np.asarray(data)
                if array.ndim != 2:
                    continue
                if not np.issubdtype(array.dtype, np.number):
                    continue
                if np.issubdtype(array.dtype, np.complexfloating):
                    continue

                # Prefer the SCI extension; otherwise keep the first valid HDU.
                if hdu_data is None or hdu.name.upper() == "SCI":
                    hdu_index = index
                    # Copy so the data stays usable after the file is closed.
                    hdu_data = np.array(array, dtype=np.float64, copy=True)
                    if hdu.name.upper() == "SCI":
                        break
    except (OSError, ValueError) as exc:
        raise ValueError(f"FITS dosyası okunamadı veya bozuk: {path}") from exc

    if hdu_data is None:
        raise ValueError(
            "FITS dosyasında geçerli iki boyutlu sayısal görüntü HDU'su "
            f"bulunamadı: {path}"
        )

    return hdu_index, hdu_data


def _load_raster(path):
    """Read a PNG/JPEG file as an 8-bit grayscale image."""
    image = cv2.imread(str(path), cv2.IMREAD_COLOR)
    if image is None:
        raise ValueError(f"Görüntü dosyası okunamadı veya bozuk: {path}")

    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    invalid_pixels = int(gray.size - np.count_nonzero(np.isfinite(gray)))
    return gray, invalid_pixels


def _normalize_fits(data, lower, upper):
    """Map finite FITS values to 0-255 using percentile limits."""
    finite_mask = np.isfinite(data)
    invalid_pixels = int(data.size - np.count_nonzero(finite_mask))
    if invalid_pixels == data.size:
        raise ValueError("Görüntüde sonlu piksel bulunamadı.")

    valid_values = data[finite_mask]
    low_value = float(np.percentile(valid_values, lower))
    high_value = float(np.percentile(valid_values, upper))

    # A completely flat image carries no contrast: return zeros as required.
    if float(np.ptp(valid_values)) == 0.0:
        return (
            np.zeros(data.shape, dtype=np.uint8),
            low_value,
            high_value,
            invalid_pixels,
        )

    # The percentile window can collapse (e.g. a mostly constant background);
    # fall back to the full finite range instead of producing an all-zero image.
    if high_value <= low_value:
        low_value = float(valid_values.min())
        high_value = float(valid_values.max())

    # Invalid pixels are mapped to the lower limit (black), then clipped.
    filled = np.nan_to_num(data, nan=low_value, posinf=low_value, neginf=low_value)
    clipped = np.clip(filled, low_value, high_value)
    scaled = np.clip((clipped - low_value) / (high_value - low_value), 0.0, 1.0)
    image = np.rint(scaled * 255.0).astype(np.uint8)

    return image, low_value, high_value, invalid_pixels


def _resize_to_max_side(image, max_side):
    """Shrink the longest side to ``max_side`` while preserving aspect ratio."""
    height, width = image.shape
    longest = max(height, width)
    if longest <= max_side:
        return image

    scale = max_side / longest
    new_width = max(1, int(round(width * scale)))
    new_height = max(1, int(round(height * scale)))

    return cv2.resize(
        image, (new_width, new_height), interpolation=cv2.INTER_AREA
    )


def load_image(path, *, lower=0.5, upper=99.9, max_side=1024):
    """Load an astronomical image as 2D grayscale ``uint8``.

    Parameters
    ----------
    path : str | os.PathLike
        FITS, PNG or JPEG file.  Files are only read, never written.
    lower, upper : float, optional
        Percentile limits used to normalize FITS data (default 0.5 / 99.9).
    max_side : int | None, optional
        Maximum length of the longest side.  ``None`` disables resizing.

    Returns
    -------
    image : numpy.ndarray
        Two-dimensional ``uint8`` array in the 0-255 range.
    metadata : dict
        JSON-compatible metadata with the keys ``source_format``,
        ``original_shape``, ``working_shape``, ``hdu``, ``limits`` and
        ``invalid_pixels``.

    Raises
    ------
    FileNotFoundError
        If ``path`` does not exist.
    ValueError
        If the path, the file contents or the parameters are invalid.
    """
    lower, upper, max_side = _validate_parameters(lower, upper, max_side)
    path, suffix = _validate_path(path)

    if suffix in _FITS_SUFFIXES:
        source_format = "fits"
        hdu_index, data = _load_fits(path)
        image, low_value, high_value, invalid_pixels = _normalize_fits(
            data, lower, upper
        )
        limits = {"lower": low_value, "upper": high_value}
    else:
        source_format = suffix.lstrip(".")
        image, invalid_pixels = _load_raster(path)
        hdu_index = None
        limits = None

    # Shape before resizing, as returned by the loader.
    original_shape = [int(value) for value in image.shape]

    if max_side is not None:
        image = _resize_to_max_side(image, max_side)

    working_shape = [int(value) for value in image.shape]

    metadata = {
        "source_format": source_format,
        "original_shape": original_shape,
        "working_shape": working_shape,
        "hdu": hdu_index,
        "limits": limits,
        "invalid_pixels": invalid_pixels,
    }

    return image, metadata
