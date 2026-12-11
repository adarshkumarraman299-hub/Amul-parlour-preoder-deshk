from conftest import auth
def test_seed_analytics(client):
    r=client.get("/admin/analytics/parlours",headers=auth(client,"admin@desk.test"))
    assert r.status_code==200 and len(r.json())==6
def test_order_stock_and_visibility(client):
    h=auth(client,"customer1@mail.test")
    r=client.post("/orders",headers=h,json={"parlour_id":1,"pickup_slot":"11:00","items":[{"product_id":4,"quantity":2},{"product_id":1,"quantity":3}]})
    assert r.status_code==201 and r.json()["total_inr"]==685
    assert client.get("/orders",headers=h).status_code==200
