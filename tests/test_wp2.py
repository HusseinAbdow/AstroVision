import numpy as np
import pytest

from src.denoise import denoise, edge_strength


@pytest.mark.parametrize("method", ["none", "gaussian", "median", "bilateral"])
def test_methods(method):
    a = np.arange(256, dtype=np.uint8).reshape(16, 16)
    old = a.copy()
    b = denoise(a, method=method)
    assert b.shape == a.shape and b.dtype == a.dtype and np.array_equal(a, old)
    if method == "none":
        assert np.array_equal(a, b)


def test_none_returns_an_independent_copy():
    a = np.arange(256, dtype=np.uint8).reshape(16, 16)
    b = denoise(a, method="none")
    assert b is not a
    assert not np.shares_memory(a, b)


def test_filters_reduce_a_noisy_image():
    # Deterministic noise makes the comparison repeatable.
    # Tekrarlanabilir karşılaştırma için belirlenimci gürültü kullan.
    rng = np.random.default_rng(42)
    base = np.tile(np.arange(0, 256, 8, dtype=np.uint8), (32, 1))
    noise = rng.integers(0, 50, size=base.shape, dtype=np.uint8)
    image = np.clip(base.astype(np.int16) + noise, 0, 255).astype(np.uint8)

    for method in ("gaussian", "median", "bilateral"):
        filtered = denoise(image, method=method)
        assert filtered.shape == image.shape
        assert filtered.dtype == np.uint8
        assert not np.array_equal(image, filtered)


def test_filters_reduce_flat_field_noise():
    # A flat field with additive noise: filtering should lower the spread.
    # Düz alan + gürültü: filtreleme dağılımı küçültmelidir.
    rng = np.random.default_rng(7)
    image = np.clip(128 + rng.normal(0, 20, (64, 64)), 0, 255).astype(np.uint8)
    baseline = float(image.std())

    for method in ("gaussian", "median", "bilateral"):
        assert float(denoise(image, method=method).std()) < baseline


@pytest.mark.parametrize("method", ["gaussian", "median"])
def test_odd_kernel_sizes_are_accepted(method):
    image = np.arange(256, dtype=np.uint8).reshape(16, 16)
    for ksize in (1, 3, 5):
        result = denoise(image, method=method, ksize=ksize)
        assert result.shape == image.shape and result.dtype == np.uint8


def test_custom_bilateral_parameters_are_accepted():
    image = np.arange(256, dtype=np.uint8).reshape(16, 16)
    result = denoise(
        image, method="bilateral", d=7, sigma_color=50, sigma_space=50
    )
    assert result.shape == image.shape and result.dtype == np.uint8


def test_gaussian_sigma_is_accepted():
    image = np.arange(256, dtype=np.uint8).reshape(16, 16)
    result = denoise(image, method="gaussian", ksize=5, sigma=1.2)
    assert result.shape == image.shape and result.dtype == np.uint8


def test_bad_method():
    with pytest.raises(ValueError):
        denoise(np.zeros((8, 8), np.uint8), method="wrong")


def test_non_string_method():
    with pytest.raises(ValueError):
        denoise(np.zeros((8, 8), np.uint8), method=None)


@pytest.mark.parametrize("method", ["gaussian", "median"])
@pytest.mark.parametrize("ksize", [0, -3, 4, 2.5, True, "3", None])
def test_invalid_kernel_sizes(method, ksize):
    with pytest.raises(ValueError):
        denoise(np.zeros((8, 8), np.uint8), method=method, ksize=ksize)


@pytest.mark.parametrize("sigma", [-1, -0.1, float("nan"), float("inf"), True, "1"])
def test_invalid_gaussian_sigma(sigma):
    with pytest.raises(ValueError):
        denoise(np.zeros((8, 8), np.uint8), method="gaussian", sigma=sigma)


@pytest.mark.parametrize("d", [0, -1, 2.5, True, "5", None])
def test_invalid_bilateral_diameter(d):
    with pytest.raises(ValueError):
        denoise(np.zeros((8, 8), np.uint8), method="bilateral", d=d)


@pytest.mark.parametrize("name", ["sigma_color", "sigma_space"])
@pytest.mark.parametrize("value", [0, -1, float("nan"), float("inf"), True, "35"])
def test_invalid_bilateral_sigmas(name, value):
    with pytest.raises(ValueError):
        denoise(np.zeros((8, 8), np.uint8), method="bilateral", **{name: value})


@pytest.mark.parametrize(
    "method,params",
    [
        ("none", {"ksize": 3}),
        ("gaussian", {"d": 5}),
        ("median", {"sigma": 1}),
        ("bilateral", {"ksize": 3}),
    ],
)
def test_unexpected_parameters_raise(method, params):
    with pytest.raises(ValueError):
        denoise(np.zeros((8, 8), np.uint8), method=method, **params)


def test_invalid_image_contract():
    with pytest.raises(ValueError):
        denoise(np.zeros((8, 8), np.float32), method="gaussian")
    with pytest.raises(ValueError):
        denoise(np.zeros((8, 8, 3), np.uint8), method="gaussian")
    with pytest.raises(ValueError):
        denoise(np.zeros((0, 8), np.uint8), method="gaussian")


@pytest.mark.parametrize("method", ["laplacian", "sobel"])
def test_edge_strength_is_nonnegative(method):
    image = np.arange(256, dtype=np.uint8).reshape(16, 16)
    assert edge_strength(image, method=method) >= 0.0


def test_edge_strength_rejects_bad_arguments():
    image = np.zeros((8, 8), np.uint8)
    with pytest.raises(ValueError):
        edge_strength(image, method="wrong")
    with pytest.raises(ValueError):
        edge_strength(image, ksize=4)
