import numpy as np
import cv2
import pytest
from src.input_image import load_image

def test_png(tmp_path):
    p=tmp_path/'test.png'; cv2.imwrite(str(p),np.arange(64,dtype=np.uint8).reshape(8,8))
    image,meta=load_image(p,max_side=None)
    assert image.shape==(8,8) and image.dtype==np.uint8
    assert {'source_format','original_shape','working_shape','hdu','limits','invalid_pixels'} <= meta.keys()

def test_fits(tmp_path):
    from astropy.io import fits
    p=tmp_path/'test.fits'; a=np.arange(64,dtype=np.float32).reshape(8,8); a[0,0]=np.nan
    fits.writeto(p,a)
    image,meta=load_image(p,max_side=None)
    assert image.dtype==np.uint8 and image.shape==a.shape
    assert meta['invalid_pixels']==1

def test_missing(tmp_path):
    with pytest.raises((ValueError,FileNotFoundError,OSError)): load_image(tmp_path/'missing.png')
