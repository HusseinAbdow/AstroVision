"""Image enhancement methods used by WP3."""

import math
from numbers import Integral, Real

import cv2
import numpy as np

from .contracts import validate_image


# Keep the optional transform explicit until it has its own implementation.
# İsteğe bağlı dönüşümü, kendi uygulaması gelene kadar açıkça dışarıda tut.
_UNIMPLEMENTED_METHODS = {"asinh"}


def enhance(image, method="clahe", **params):
    """Enhance a grayscale uint8 image.

    Gamma correction is available with ``method="gamma"`` and an optional
    ``gamma`` parameter (default 0.6). ``none`` returns an unchanged copy.
    Histogram equalization and CLAHE are also available. Asinh remains
    unimplemented.
    """
    # Validate the shared image format before handling method-specific options.
    # Yönteme özel seçenekleri işlemeden önce ortak görüntü biçimini doğrula.
    validate_image(image)

    if not isinstance(method, str):
        raise ValueError("method must be a string.")

    if method == "none":
        # Return a copy so the caller's image stays untouched.
        # Çağıranın görüntüsü değişmesin diye bir kopya döndür.
        if params:
            unexpected = ", ".join(sorted(params))
            raise ValueError(f"Unexpected parameter(s) for method 'none': {unexpected}.")
        return image.copy()

    if method == "gamma":
        # Gamma works on normalized intensities, then scales back to uint8.
        # Gamma, normalize yoğunluklarda çalışır ve sonucu uint8 aralığına taşır.
        unexpected = params.keys() - {"gamma"}
        if unexpected:
            names = ", ".join(sorted(unexpected))
            raise ValueError(f"Unexpected parameter(s) for method 'gamma': {names}.")

        gamma = params.get("gamma", 0.6)
        # Python treats booleans as integers, but they are not gamma values.
        # Python bool değerlerini tamsayı sayar, ancak bunlar gamma değeri değildir.
        if isinstance(gamma, (bool, np.bool_)) or not isinstance(gamma, Real):
            raise ValueError("gamma must be a finite positive real number.")
        gamma = float(gamma)
        if not math.isfinite(gamma) or gamma <= 0:
            raise ValueError("gamma must be a finite positive real number.")

        # Keep precision through the power operation and round only at the end.
        # Üs alma boyunca hassasiyeti koru ve yalnızca son adımda yuvarla.
        image_float = image.astype(np.float64) / 255.0
        corrected = 255.0 * np.power(image_float, gamma)
        return np.clip(np.rint(corrected), 0, 255).astype(np.uint8)

    if method == "equalize":
        # Global equalization uses the histogram of the whole image.
        # Global eşitleme tüm görüntünün histogramını kullanır.
        unexpected = params.keys()
        if unexpected:
            names = ", ".join(sorted(unexpected))
            raise ValueError(
                f"Unexpected parameter(s) for method 'equalize': {names}."
            )
        return cv2.equalizeHist(image)

    if method == "clahe":
        # Check both CLAHE settings before passing them to OpenCV.
        # OpenCV'ye vermeden önce iki CLAHE ayarını da doğrula.
        unexpected = params.keys() - {"clip_limit", "tile_grid_size"}
        if unexpected:
            names = ", ".join(sorted(unexpected))
            raise ValueError(f"Unexpected parameter(s) for method 'clahe': {names}.")

        clip_limit = params.get("clip_limit", 2.0)
        # Booleans are not meaningful clip limits even though they are integers.
        # Bool değerleri tamsayı olsa da anlamlı kırpma sınırları değildir.
        if (
            isinstance(clip_limit, (bool, np.bool_))
            or not isinstance(clip_limit, Real)
        ):
            raise ValueError("clip_limit must be a finite positive real number.")
        clip_limit = float(clip_limit)
        if not math.isfinite(clip_limit) or clip_limit <= 0:
            raise ValueError("clip_limit must be a finite positive real number.")

        tile_grid_size = params.get("tile_grid_size", (8, 8))
        # Require the documented tuple form and positive integer tile counts.
        # Belgelenen demet biçimini ve pozitif tam sayı kutu sayılarını zorunlu tut.
        if (
            not isinstance(tile_grid_size, tuple)
            or len(tile_grid_size) != 2
            or any(
                isinstance(dimension, (bool, np.bool_))
                or not isinstance(dimension, Integral)
                or dimension <= 0
                for dimension in tile_grid_size
            )
        ):
            raise ValueError(
                "tile_grid_size must be a tuple of two positive integers."
            )

        # OpenCV expects built-in integers in the tile-grid tuple.
        # OpenCV tile ızgarası demetinde yerleşik tam sayılar bekler.
        clahe = cv2.createCLAHE(
            clipLimit=clip_limit,
            tileGridSize=(int(tile_grid_size[0]), int(tile_grid_size[1])),
        )
        return clahe.apply(image)

    if method in _UNIMPLEMENTED_METHODS:
        raise NotImplementedError(f"WP3 enhancement method '{method}' is not implemented yet.")

    raise ValueError(f"Unknown enhancement method: {method!r}.")
