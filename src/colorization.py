"""WP3 multi-band astronomical RGB composition scaffold.

Contract
--------
* Each input channel is a 2D uint8 grayscale image in the 0-255 range.
* Output is an H x W x 3 uint8 NumPy array in RGB channel order.
* OpenCV uses BGR order; convert RGB to BGR before ``cv2.imwrite`` or
  ``cv2.imshow``.
* SHO mapping: O III -> blue, H-alpha -> green, S II -> red.
* The produced colors are representative wavelength assignments, not
  calibrated human-eye colors or scientific photometric measurements.
* The grayscale enhancement functions and their signatures stay unchanged.
"""

import numpy as np

SHO_CHANNEL_MAP = {"oiii": "blue", "halpha": "green", "sii": "red"}


def validate_channel(image):
    """Return a nonempty 2D uint8 channel image or raise ``ValueError``."""
    if (
        not isinstance(image, np.ndarray)
        or image.ndim != 2
        or image.dtype != np.uint8
        or not image.size
    ):
        raise ValueError("Expected a nonempty 2D uint8 channel image.")
    return image


def check_channel_compatibility(channels):
    """Return the shared channel shape if all channels match.

    Raises ``ValueError`` for an empty list or mismatched shapes. Equal shape
    alone is not proof of spatial alignment; visual verification is required.
    """
    if not channels:
        raise ValueError("At least one channel is required.")
    shapes = {validate_channel(channel).shape for channel in channels}
    if len(shapes) != 1:
        raise ValueError(f"Channel shapes differ: {sorted(shapes)}")
    return shapes.pop()


def combine_rgb(blue, green, red):
    """Combine blue, green and red channels into an H x W x 3 uint8 RGB image."""
    raise NotImplementedError("WP3: RGB channel combination")


def combine_sho(oiii, halpha, sii):
    """Combine O III, H-alpha and S II channels using the SHO mapping.

    O III is assigned to blue, H-alpha to green and S II to red. Alignment and
    channel compatibility must be verified before composition.
    """
    raise NotImplementedError("WP3: SHO RGB composition")
