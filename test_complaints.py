from app.triage import cosine
def test_cosine():
    assert cosine([1,0],[0,1])==0
    assert abs(cosine([1,2],[1,2])-1)<1e-9
    assert cosine([0,0],[1,1])==0
