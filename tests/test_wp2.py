import numpy as np
import pytest
from src.denoise import denoise
@pytest.mark.parametrize('method',['none','gaussian','median','bilateral'])
def test_methods(method):
    a=np.arange(256,dtype=np.uint8).reshape(16,16); old=a.copy()
    b=denoise(a,method=method)
    assert b.shape==a.shape and b.dtype==a.dtype and np.array_equal(a,old)
    if method=='none': assert np.array_equal(a,b)

def test_bad_method():
    with pytest.raises(ValueError): denoise(np.zeros((8,8),np.uint8),method='wrong')
