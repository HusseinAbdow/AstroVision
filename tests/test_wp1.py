import hashlib
import json

import cv2
import numpy as np
import pytest
from astropy.io import fits

from src.input_image import load_image

REQUIRED_KEYS = {
    "source_format",
    "original_shape",
    "working_shape",
    "hdu",
    "limits",
    "invalid_pixels",
}


def _write_png(tmp_path, array, name="test.png"):
    path = tmp_path / name
    assert cv2.imwrite(str(path), array)
    return path


def test_png(tmp_path):
    array = (np.arange(64, dtype=np.uint8) * 3).reshape(8, 8)
    path = _write_png(tmp_path, array)

    image, meta = load_image(path, max_side=None)

    assert image.shape == (8, 8)
    assert image.dtype == np.uint8
    assert np.array_equal(image, array)
    assert REQUIRED_KEYS <= meta.keys()
    assert meta["source_format"] == "png"
    assert meta["original_shape"] == [8, 8]
    assert meta["working_shape"] == [8, 8]
    assert meta["hdu"] is None
    assert meta["limits"] is None
    assert meta["invalid_pixels"] == 0
    json.dumps(meta)  # metadata must be JSON compatible


def test_jpeg(tmp_path):
    bgr = np.zeros((8, 8, 3), dtype=np.uint8)
    bgr[..., 0] = np.arange(64, dtype=np.uint8).reshape(8, 8)
    path = tmp_path / "test.jpg"
    assert cv2.imwrite(str(path), bgr)

    image, meta = load_image(path, max_side=None)

    assert image.ndim == 2
    assert image.dtype == np.uint8
    assert meta["source_format"] in {"jpg", "jpeg"}
    assert meta["hdu"] is None


def test_fits_handles_nan_and_inf(tmp_path):
    array = np.arange(64, dtype=np.float32).reshape(8, 8)
    array[0, 0] = np.nan
    array[1, 1] = np.inf
    array[2, 2] = -np.inf
    path = tmp_path / "test.fits"
    fits.writeto(path, array)

    image, meta = load_image(path, max_side=None)

    assert image.shape == array.shape
    assert image.dtype == np.uint8
    assert image.min() >= 0 and image.max() <= 255
    assert meta["invalid_pixels"] == 3
    assert image[0, 0] == image[1, 1] == image[2, 2] == 0
    assert meta["limits"]["lower"] < meta["limits"]["upper"]


def test_fits_constant_image_returns_zeros(tmp_path):
    path = tmp_path / "constant.fits"
    fits.writeto(path, np.full((6, 6), 7.0, dtype=np.float32))

    image, meta = load_image(path, max_side=None)

    assert image.dtype == np.uint8
    assert np.all(image == 0)
    assert meta["limits"]["lower"] == pytest.approx(7.0)
    assert meta["limits"]["upper"] == pytest.approx(7.0)


def test_fits_constant_image_with_nan_returns_zeros(tmp_path):
    array = np.full((6, 6), 7.0, dtype=np.float32)
    array[0, 0] = np.nan
    path = tmp_path / "constant_nan.fits"
    fits.writeto(path, array)

    image, meta = load_image(path, max_side=None)

    assert np.all(image == 0)
    assert meta["invalid_pixels"] == 1


def test_fits_all_invalid_pixels_raise(tmp_path):
    path = tmp_path / "all_nan.fits"
    fits.writeto(path, np.full((5, 5), np.nan, dtype=np.float32))

    with pytest.raises(ValueError):
        load_image(path)


def test_fits_without_image_hdu_raises(tmp_path):
    path = tmp_path / "header_only.fits"
    fits.HDUList([fits.PrimaryHDU()]).writeto(path)

    with pytest.raises(ValueError):
        load_image(path)


def test_fits_prefers_sci_extension(tmp_path):
    primary = np.arange(16, dtype=np.float32).reshape(4, 4)
    sci = np.arange(25, dtype=np.float32).reshape(5, 5)
    path = tmp_path / "sci.fits"
    fits.HDUList(
        [fits.PrimaryHDU(primary), fits.ImageHDU(sci, name="SCI")]
    ).writeto(path)

    image, meta = load_image(path, max_side=None)

    assert image.shape == (5, 5)
    assert meta["hdu"] == 1


def test_fits_skips_three_dimensional_hdu(tmp_path):
    primary = np.zeros((2, 4, 4), dtype=np.float32)
    sci = np.arange(25, dtype=np.float32).reshape(5, 5)
    path = tmp_path / "three_d.fits"
    fits.HDUList(
        [fits.PrimaryHDU(primary), fits.ImageHDU(sci, name="SCI")]
    ).writeto(path)

    image, meta = load_image(path, max_side=None)

    assert image.shape == (5, 5)
    assert meta["hdu"] == 1


def test_fits_collapsed_percentile_window_keeps_contrast(tmp_path):
    array = np.zeros((40, 40), dtype=np.float32)
    array[0, 0] = 100.0
    path = tmp_path / "sparse.fits"
    fits.writeto(path, array)

    image, meta = load_image(path, max_side=None)

    # p99.9 collapses onto the background, but the image is not constant.
    assert image.max() == 255
    assert meta["limits"]["upper"] == pytest.approx(100.0)


def test_resize_preserves_aspect_ratio_and_does_not_upscale(tmp_path):
    path = _write_png(tmp_path, np.zeros((8, 16), dtype=np.uint8), "wide.png")

    image, meta = load_image(path, max_side=8)
    assert image.shape == (4, 8)
    assert meta["original_shape"] == [8, 16]
    assert meta["working_shape"] == [4, 8]

    image, meta = load_image(path, max_side=32)
    assert image.shape == (8, 16)
    assert meta["working_shape"] == [8, 16]


def test_missing_file_raises(tmp_path):
    with pytest.raises(FileNotFoundError):
        load_image(tmp_path / "missing.png")


def test_empty_file_raises(tmp_path):
    path = tmp_path / "empty.png"
    path.write_bytes(b"")

    with pytest.raises(ValueError):
        load_image(path)


def test_unsupported_suffix_raises(tmp_path):
    path = tmp_path / "image.txt"
    path.write_text("not an image")

    with pytest.raises(ValueError):
        load_image(path)


def test_directory_path_raises(tmp_path):
    with pytest.raises(ValueError):
        load_image(tmp_path)


@pytest.mark.parametrize(
    "kwargs",
    [
        {"lower": 99.9, "upper": 0.5},
        {"lower": -1},
        {"upper": 101},
        {"lower": float("nan")},
        {"lower": "0.5"},
        {"lower": True},
        {"max_side": 0},
        {"max_side": -5},
        {"max_side": 1.5},
        {"max_side": True},
        {"max_side": "1024"},
    ],
)
def test_invalid_parameters_raise(tmp_path, kwargs):
    path = _write_png(tmp_path, np.zeros((4, 4), dtype=np.uint8))

    with pytest.raises(ValueError):
        load_image(path, **kwargs)


def test_source_fits_is_not_modified(tmp_path):
    path = tmp_path / "source.fits"
    fits.writeto(path, np.arange(64, dtype=np.float32).reshape(8, 8))
    before = hashlib.sha256(path.read_bytes()).hexdigest()

    load_image(path)

    assert hashlib.sha256(path.read_bytes()).hexdigest() == before
