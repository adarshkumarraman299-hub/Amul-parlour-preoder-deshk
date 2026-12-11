from conftest import auth
def test_login_and_me(client):
    h=auth(client,"customer1@mail.test")
    r=client.get("/users/me",headers=h); assert r.status_code==200 and r.json()["id"]==8
def test_register(client):
    r=client.post("/auth/register",json={"full_name":"Test User","email":"new@test.test","password":"Password123"})
    assert r.status_code==201 and "hashed_password" not in r.text
def test_duplicate(client):
    client.post("/auth/register",json={"full_name":"Test User","email":"dup@test.test","password":"Password123"})
    assert client.post("/auth/register",json={"full_name":"Test User","email":"DUP@test.test","password":"Password123"}).status_code==409
def test_wrong_password(client): assert client.post("/auth/login",json={"email":"customer1@mail.test","password":"wrongwrong"}).status_code==401
def test_long_utf8_password(client): assert client.post("/auth/register",json={"full_name":"Test User","email":"long@test.test","password":"é"*40}).status_code==422
def test_expired_token_and_process_time(client):
    import jwt
    token=jwt.encode({"sub":"8","role":"customer","exp":1},"test-secret-which-is-at-least-32-bytes!!",algorithm="HS256")
    r=client.get("/users/me",headers={"Authorization":"Bearer "+token})
    assert r.status_code==401 and "x-process-time" in r.headers
def test_role_analytics(client):
    assert client.get("/admin/analytics/parlours",headers=auth(client,"customer1@mail.test")).status_code==403
