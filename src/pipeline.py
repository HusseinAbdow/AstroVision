"""Shared integration scaffold. Modules are intentionally unimplemented at kickoff."""
from .contracts import validate_image
from .denoise import denoise
from .enhance import enhance
from .adaptive import selective_enhance

def run_pipeline(image, *, denoise_method='bilateral', enhance_method='clahe',
                 denoise_params=None, enhance_params=None, selective=True, selective_params=None):
    original = validate_image(image).copy()
    denoised = denoise(original.copy(), method=denoise_method, **(denoise_params or {}))
    enhanced = enhance(denoised.copy(), method=enhance_method, **(enhance_params or {}))
    if selective:
        final, mask = selective_enhance(denoised.copy(), enhanced.copy(), **(selective_params or {}))
    else:
        final, mask = enhanced.copy(), None
    return dict(original=original, denoised=denoised, enhanced=enhanced, final=final, mask=mask)
