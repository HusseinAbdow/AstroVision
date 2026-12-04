import numpy as np

def validate_image(image):
    """Shared contract: nonempty grayscale uint8 image."""
    if not isinstance(image, np.ndarray) or image.ndim != 2 or image.dtype != np.uint8 or not image.size:
        raise ValueError('Expected a nonempty 2D uint8 image.')
    return image
