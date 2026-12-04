import numpy as np
import pytest
from src.contracts import validate_image


def test_valid_contract_image():
    image = np.zeros((8, 8), dtype=np.uint8)
    assert validate_image(image) is image


def test_invalid_input():
    with pytest.raises(ValueError):
        validate_image(np.zeros((3, 3), dtype=np.float32))
