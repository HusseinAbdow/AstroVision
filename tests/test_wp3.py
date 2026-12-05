import numpy as np
import pytest

from src.enhance import enhance


# Check that the basic methods keep the image contract intact.
# Temel yöntemlerin görüntü sözleşmesini koruduğunu doğrula.
@pytest.mark.parametrize("method", ["none", "gamma"])
def test_implemented_methods_preserve_shape_dtype_and_input(method):
    image = np.arange(256, dtype=np.uint8).reshape(16, 16)
    original = image.copy()

    result = enhance(image, method=method)

    assert result.shape == image.shape
    assert result.dtype == np.uint8
    assert np.array_equal(image, original)
    if method == "none":
        assert np.array_equal(result, image)


# Compare gamma with the approved formula, including final rounding.
# Gamma'yı son yuvarlama adımı dâhil onaylanan formülle karşılaştır.
def test_gamma_uses_approved_formula_and_rint_rounding():
    image = np.array([[0, 1, 64, 128, 255]], dtype=np.uint8)
    gamma = 0.6
    expected = np.clip(
        np.rint(255.0 * np.power(image.astype(np.float64) / 255.0, gamma)),
        0,
        255,
    ).astype(np.uint8)

    result = enhance(image, method="gamma", gamma=gamma)

    assert np.array_equal(result, expected)
    assert result[0, 0] == 0
    assert result[0, -1] == 255
    assert np.all(np.diff(result[0].astype(np.int16)) >= 0)


def test_gamma_one_is_identity_and_gamma_below_one_brightens():
    image = np.full((16, 16), 64, dtype=np.uint8)

    assert np.array_equal(enhance(image, "gamma", gamma=1), image)
    assert enhance(image, "gamma", gamma=0.5).mean() > image.mean()


@pytest.mark.parametrize("gamma", [np.float32(0.5), 1e6])
def test_gamma_accepts_positive_real_values_without_upper_limit(gamma):
    image = np.array([[0, 64, 255]], dtype=np.uint8)

    result = enhance(image, "gamma", gamma=gamma)

    assert result.shape == image.shape
    assert result.dtype == np.uint8
    assert result[0, 0] == 0
    assert result[0, -1] == 255


def test_gamma_defaults_to_point_six():
    image = np.array([[0, 1, 64, 128, 255]], dtype=np.uint8)

    assert np.array_equal(
        enhance(image, "gamma"), enhance(image, "gamma", gamma=0.6)
    )


# Use a small known histogram so the equalized mapping is easy to verify.
# Eşitlenmiş değerleri kolayca doğrulamak için küçük ve bilinen bir histogram kullan.
def test_equalize_histogram_mapping_shape_dtype_and_input_preservation():
    image = np.array([[0, 64], [128, 255]], dtype=np.uint8)
    original = image.copy()

    result = enhance(image, method="equalize")

    assert np.array_equal(result, np.array([[0, 85], [170, 255]], dtype=np.uint8))
    assert result.shape == image.shape
    assert result.dtype == np.uint8
    assert np.array_equal(image, original)


def test_equalize_rejects_parameters():
    with pytest.raises(ValueError, match="Unexpected parameter"):
        enhance(np.zeros((2, 2), dtype=np.uint8), method="equalize", clip_limit=2)


# The call without a method checks that CLAHE is the public default.
# Yöntem belirtmeyen çağrı, CLAHE'nin varsayılan olduğunu doğrular.
def test_clahe_defaults_and_preserves_shape_dtype_and_input():
    image = np.arange(256, dtype=np.uint8).reshape(16, 16)
    original = image.copy()

    result = enhance(image)
    explicit_defaults = enhance(
        image, method="clahe", clip_limit=2.0, tile_grid_size=(8, 8)
    )

    assert np.array_equal(result, explicit_defaults)
    assert result.shape == image.shape
    assert result.dtype == np.uint8
    assert np.array_equal(image, original)


# Reject values that OpenCV accepts ambiguously or cannot use as a tile grid.
# OpenCV'nin belirsiz yorumlayacağı veya ızgarada kullanamayacağı değerleri reddet.
@pytest.mark.parametrize(
    "clip_limit", [0, -1, np.nan, np.inf, -np.inf, True, np.bool_(False), "2.0"]
)
def test_clahe_rejects_invalid_clip_limit(clip_limit):
    with pytest.raises(ValueError, match="clip_limit"):
        enhance(np.zeros((4, 4), dtype=np.uint8), method="clahe", clip_limit=clip_limit)


# The documented setting is a two-item tuple of positive integer dimensions.
# Belgelenen ayar, pozitif tam sayı boyutlardan oluşan iki elemanlı bir demettir.
@pytest.mark.parametrize(
    "tile_grid_size",
    [
        [8, 8],
        (8,),
        (8, 8, 8),
        (0, 8),
        (-1, 8),
        (8, 1.5),
        (True, 8),
        (np.bool_(True), 8),
    ],
)
def test_clahe_rejects_invalid_tile_grid_size(tile_grid_size):
    with pytest.raises(ValueError, match="tile_grid_size"):
        enhance(
            np.zeros((4, 4), dtype=np.uint8),
            method="clahe",
            tile_grid_size=tile_grid_size,
        )


def test_clahe_accepts_positive_numpy_integer_tile_dimensions():
    image = np.arange(256, dtype=np.uint8).reshape(16, 16)

    result = enhance(image, method="clahe", tile_grid_size=(np.int64(4), np.int32(4)))

    assert result.shape == image.shape
    assert result.dtype == np.uint8


@pytest.mark.parametrize(
    ("method", "parameter"),
    [("clahe", {"unknown": 1}), ("equalize", {"unknown": 1})],
)
def test_histogram_methods_reject_unexpected_parameters(method, parameter):
    with pytest.raises(ValueError, match="Unexpected parameter"):
        enhance(np.zeros((4, 4), dtype=np.uint8), method=method, **parameter)


@pytest.mark.parametrize(
    "gamma",
    [0, -0.1, np.nan, np.inf, -np.inf, True, False, np.bool_(True), "0.6"],
)
def test_gamma_rejects_invalid_values(gamma):
    with pytest.raises(ValueError, match="gamma"):
        enhance(np.zeros((2, 2), dtype=np.uint8), "gamma", gamma=gamma)


@pytest.mark.parametrize(
    "image",
    [
        np.zeros((2, 2), dtype=np.float32),
        np.zeros((2, 2, 1), dtype=np.uint8),
        np.zeros((0, 2), dtype=np.uint8),
    ],
)
def test_gamma_rejects_images_outside_shared_contract(image):
    with pytest.raises(ValueError):
        enhance(image, "gamma")


def test_asinh_remains_unimplemented():
    with pytest.raises(NotImplementedError, match="not implemented"):
        enhance(np.zeros((2, 2), dtype=np.uint8), method="asinh")


def test_unknown_method_and_unexpected_gamma_parameter_fail_explicitly():
    image = np.zeros((2, 2), dtype=np.uint8)

    with pytest.raises(ValueError, match="Unknown enhancement method"):
        enhance(image, method="gammaish")
    with pytest.raises(ValueError, match="Unexpected parameter"):
        enhance(image, method="gamma", scale=2)
