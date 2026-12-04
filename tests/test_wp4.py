import numpy as np
from src.adaptive import selective_enhance

def test_selective():
    a=np.array([[20,220],[40,180]],np.uint8); b=np.array([[100,255],[120,255]],np.uint8)
    old=a.copy(); candidate=b.copy()
    out,mask=selective_enhance(a,b,threshold=110,strength=.8,softness=30)
    assert out.dtype==np.uint8 and out.shape==a.shape
    assert mask.dtype==np.float32 and mask.shape==a.shape and mask.min()>=0 and mask.max()<=1
    assert np.array_equal(out[:,1],a[:,1]) and np.all(out[:,0]>a[:,0])
    assert np.array_equal(a,old) and np.array_equal(b,candidate)
    out,_=selective_enhance(a,b,strength=0)
    assert np.array_equal(out,a)
