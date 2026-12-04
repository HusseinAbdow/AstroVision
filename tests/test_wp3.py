import numpy as np
import pytest
from src.enhance import enhance
@pytest.mark.parametrize('method',['none','gamma','equalize','clahe'])
def test_methods(method):
    a=np.arange(256,dtype=np.uint8).reshape(16,16); old=a.copy()
    b=enhance(a,method=method)
    assert b.shape==a.shape and b.dtype==a.dtype and np.array_equal(a,old)
    if method=='none': assert np.array_equal(a,b)

def test_gamma():
    a=np.full((16,16),64,np.uint8)
    assert np.array_equal(enhance(a,'gamma',gamma=1),a)
    assert enhance(a,'gamma',gamma=.5).mean()>a.mean()
