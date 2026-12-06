"""Noise reduction methods used by WP2.

All functions follow the shared contract: a nonempty 2D grayscale ``uint8``
image enters and a same-sized ``uint8`` image leaves. The input is never
modified in place.
"""

import math
from numbers import Integral, Real

import cv2
import numpy as np

from .contracts import validate_image

_METHODS = {"none", "gaussian", "median", "bilateral"}


def _positive_odd_int(value, name):
    """Validate a positive odd kernel size (bool values are rejected)."""
    # Kernel boyutu pozitif ve tek olmalı; bool değerleri tamsayı saymayız.
    if isinstance(value, (bool, np.bool_)) or not isinstance(value, Integral):
        raise ValueError(f"{name} must be a positive odd integer.")
    value = int(value)
    if value <= 0 or value % 2 == 0:
        raise ValueError(f"{name} must be a positive odd integer.")
    return value


def _positive_int(value, name):
    """Validate a positive integer parameter."""
    if isinstance(value, (bool, np.bool_)) or not isinstance(value, Integral):
        raise ValueError(f"{name} must be a positive integer.")
    value = int(value)
    if value <= 0:
        raise ValueError(f"{name} must be a positive integer.")
    return value


def _positive_real(value, name):
    """Validate a finite, strictly positive real parameter."""
    if isinstance(value, (bool, np.bool_)) or not isinstance(value, Real):
        raise ValueError(f"{name} must be a finite positive number.")
    value = float(value)
    if not math.isfinite(value) or value <= 0:
        raise ValueError(f"{name} must be a finite positive number.")
    return value


def _nonnegative_real(value, name):
    """Validate a finite, non-negative real parameter."""
    if isinstance(value, (bool, np.bool_)) or not isinstance(value, Real):
        raise ValueError(f"{name} must be a finite non-negative number.")
    value = float(value)
    if not math.isfinite(value) or value < 0:
        raise ValueError(f"{name} must be a finite non-negative number.")
    return value


def _reject_unexpected(params, allowed, method):
    """Raise a clear error for parameters that the selected method ignores."""
    unexpected = params.keys() - allowed
    if unexpected:
        names = ", ".join(sorted(unexpected))
        raise ValueError(f"Unexpected parameter(s) for method '{method}': {names}.")


def denoise(image, method="bilateral", **params):
    """Reduce noise in a grayscale uint8 image.

    Supported methods
    -----------------
    ``none``
        Return an unchanged copy (baseline for comparisons).
    ``gaussian``
        Linear Gaussian smoothing; ``ksize=3``, ``sigma=0`` (auto).
    ``median``
        Median filter, useful against salt-and-pepper noise; ``ksize=3``.
    ``bilateral``
        Edge-preserving smoothing; ``d=5``, ``sigma_color=35``,
        ``sigma_space=35``.

    Unknown methods and invalid parameters raise ``ValueError``.
    """
    # Ortak görüntü sözleşmesini her yöntemden önce doğrula.
    validate_image(image)

    if not isinstance(method, str):
        raise ValueError("method must be a string.")
    if method not in _METHODS:
        raise ValueError(f"Unknown denoising method: {method!r}.")

    if method == "none":
        # Hiç filtre uygulama; yine de kopya döndür ki giriş değişmesin.
        _reject_unexpected(params, set(), method)
        return image.copy()

    if method == "gaussian":
        _reject_unexpected(params, {"ksize", "sigma"}, method)
        ksize = _positive_odd_int(params.get("ksize", 3), "ksize")
        sigma = _nonnegative_real(params.get("sigma", 0), "sigma")
        # sigma=0 ise OpenCV standart sapmayı kernel boyutundan hesaplar.
        # With sigma=0 OpenCV derives the standard deviation from ksize.
        return cv2.GaussianBlur(image, (ksize, ksize), sigmaX=sigma)

    if method == "median":
        _reject_unexpected(params, {"ksize"}, method)
        ksize = _positive_odd_int(params.get("ksize", 3), "ksize")
        # Medyan filtresi kenarları korur; büyük kernel küçük yıldızları silebilir.
        # The median filter preserves edges; a large kernel can erase small stars.
        return cv2.medianBlur(image, ksize)

    # method == "bilateral"
    _reject_unexpected(params, {"d", "sigma_color", "sigma_space"}, method)
    d = _positive_int(params.get("d", 5), "d")
    sigma_color = _positive_real(params.get("sigma_color", 35), "sigma_color")
    sigma_space = _positive_real(params.get("sigma_space", 35), "sigma_space")
    # Bilateral, benzer yoğunluktaki komşuları ortalar; böylece kenarlar korunur.
    # Bilateral averages similar-intensity neighbours, so edges are preserved.
    return cv2.bilateralFilter(image, d, sigma_color, sigma_space)


def edge_strength(image, method="laplacian", ksize=3):
    """Return mean absolute edge response for a simple detail comparison.

    This optional helper is not part of the denoising pipeline. A large drop
    after filtering suggests that fine detail (including small stars) was
    smoothed away, while a smaller drop suggests better structure preservation.
    """
    validate_image(image)

    if method not in {"laplacian", "sobel"}:
        raise ValueError(f"Unknown edge method: {method!r}.")
    ksize = _positive_odd_int(ksize, "ksize")

    # Float response avoids uint8 saturation before the absolute value.
    # Doygunluğu önlemek için kenar tepkisini float olarak hesapla.
    image_float = image.astype(np.float32)
    if method == "laplacian":
        response = cv2.Laplacian(image_float, cv2.CV_32F, ksize=ksize)
    else:
        grad_x = cv2.Sobel(image_float, cv2.CV_32F, 1, 0, ksize=ksize)
        grad_y = cv2.Sobel(image_float, cv2.CV_32F, 0, 1, ksize=ksize)
        response = cv2.magnitude(grad_x, grad_y)

    return float(np.mean(np.abs(response)))
