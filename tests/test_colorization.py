import numpy as np
import pytest
from src.colorization import (
    check_channel_compatibility,
    combine_sho,
    validate_channel,
)


def test_channel_validation():
    with pytest.raises(ValueError):
        validate_channel(np.zeros((4, 4), dtype=np.float32))


def test_channel_compatibility_mismatch():
    with pytest.raises(ValueError):
        check_channel_compatibility(
            [np.zeros((4, 4), np.uint8), np.zeros((5, 5), np.uint8)]
        )


def test_sho_rgb_contract():
    oiii = np.full((4, 4), 10, np.uint8)
    halpha = np.full((4, 4), 20, np.uint8)
    sii = np.full((4, 4), 30, np.uint8)

    rgb = combine_sho(oiii, halpha, sii)

    assert rgb.shape == (4, 4, 3) and rgb.dtype == np.uint8
    assert np.array_equal(rgb[..., 0], oiii)
    assert np.array_equal(rgb[..., 1], halpha)
    assert np.array_equal(rgb[..., 2], sii)
