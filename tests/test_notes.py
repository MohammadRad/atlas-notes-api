import pytest
from httpx import AsyncClient
from fastapi import status
from app.main import app

@pytest.mark.anyio
async def test_healthz():
    async with AsyncClient(app=app, base_url="http://test") as ac:
        r = await ac.get("/healthz")
    assert r.status_code == status.HTTP_200_OK

@pytest.mark.anyio
async def test_auth_and_notes_flow():
    async with AsyncClient(app=app, base_url="http://test") as ac:
        r = await ac.post("/api/v1/auth/register", json={"email":"a@b.c","password":"Test1234"})
        assert r.status_code == 200
        token = r.json()["access_token"]
        headers = {"Authorization": f"Bearer {token}"}

        # create note
        r = await ac.post("/api/v1/notes", headers=headers, json={"title":"First","content":"hello","tags":["work","ideas"]})
        assert r.status_code == 201
        note_id = r.json()["id"]

        # list
        r = await ac.get("/api/v1/notes?tag=work", headers=headers)
        assert r.status_code == 200
        assert r.json()["total"] >= 1

        # get
        r = await ac.get(f"/api/v1/notes/{note_id}", headers=headers)
        assert r.status_code == 200
        assert r.json()["title"] == "First"

        # update
        r = await ac.patch(f"/api/v1/notes/{note_id}", headers=headers, json={"title":"First v2","tags":["work"]})
        assert r.status_code == 200
        assert "work" in r.json()["tags"]

        # delete
        r = await ac.delete(f"/api/v1/notes/{note_id}", headers=headers)
        assert r.status_code == 204
