import numpy as np
import json
from src.metrics import image_metrics

def test_metrics():
    a=np.array([[0,15],[250,255]],np.uint8)
    m=image_metrics(a); json.dumps(m)
    assert m['mean']==130 and m['dark_pct']==50 and m['saturated_pct']==50
    assert len(m['histogram'])==256 and sum(m['histogram'])==4
    assert abs(m['std']-a.std())<1e-6
