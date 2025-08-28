import pytest

@pytest.mark.asyncio
async def test_signup_and_login_flow(client):
    # signup
    r = await client.post("/api/auth/signup", json={"email": "a@a.com", "password": "password123"})
    assert r.status_code == 201, r.text
    # login
    r = await client.post("/api/auth/login", json={"email": "a@a.com", "password": "password123"})
    assert r.status_code == 200, r.text
    data = r.json()
    assert "access_token" in data and "refresh_token" in data
