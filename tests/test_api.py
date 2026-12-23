import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

import backend.main as backend_main
from backend.database import Base, get_db
from backend.main import app


@pytest.fixture()
def client(monkeypatch):
    engine = create_engine(
        "sqlite:///:memory:",
        connect_args={"check_same_thread": False},
        poolclass=StaticPool,
    )
    monkeypatch.setattr(backend_main, "engine", engine)
    TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
    Base.metadata.create_all(bind=engine)

    def override_get_db():
        db = TestingSessionLocal()
        try:
            yield db
        finally:
            db.close()

    app.dependency_overrides[get_db] = override_get_db
    with TestClient(app) as test_client:
        yield test_client
    app.dependency_overrides.clear()


def test_health(client: TestClient):
    resp = client.get("/health")
    assert resp.status_code == 200
    assert resp.json() == {"status": "ok"}


def test_rental_crud_flow(client: TestClient):
    # List empty
    resp = client.get("/api/rentals")
    assert resp.status_code == 200
    assert resp.json() == []

    # Create
    payload = {
        "nama": "Andi Sholihin",
        "jenis_kelamin": "Laki-Laki",
        "alamat": "Surabaya",
        "jenis_kendaraan": "mpv",
        "no_hp": "081234567890",
        "jaminan": "KTP",
        "harga": "RP.600.000",
    }
    resp = client.post("/api/rentals", json=payload)
    assert resp.status_code == 201
    created = resp.json()
    assert created["id"] == 1
    assert created["nama"] == "Andi Sholihin"

    # Read one
    resp = client.get("/api/rentals/1")
    assert resp.status_code == 200
    assert resp.json()["jenis_kendaraan"] == "mpv"

    # Update
    updated_payload = {**payload, "jenis_kendaraan": "minibus", "harga": "RP.525.000"}
    resp = client.put("/api/rentals/1", json=updated_payload)
    assert resp.status_code == 200
    assert resp.json()["jenis_kendaraan"] == "minibus"
    assert resp.json()["harga"] == "RP.525.000"

    # Delete
    resp = client.delete("/api/rentals/1")
    assert resp.status_code == 204

    # Verify 404 after delete
    resp = client.get("/api/rentals/1")
    assert resp.status_code == 404
