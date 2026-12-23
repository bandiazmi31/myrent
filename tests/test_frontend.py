from unittest.mock import MagicMock, patch

import pytest

from frontend.app import app as flask_app


@pytest.fixture()
def web_client():
    flask_app.config["TESTING"] = True
    with flask_app.test_client() as client:
        yield client


def _mock_response(status_code=200, json_data=None):
    resp = MagicMock()
    resp.status_code = status_code
    resp.json.return_value = json_data if json_data is not None else []
    resp.raise_for_status.return_value = None
    return resp


def test_index_renders_rentals(web_client):
    sample = [
        {
            "id": 1,
            "nama": "Budi Santoso",
            "jenis_kelamin": "Laki-Laki",
            "alamat": "Jakarta",
            "jenis_kendaraan": "pickup",
            "no_hp": "081111222333",
            "jaminan": "SIM A",
            "harga": "RP.375.000",
        }
    ]
    mock_client = MagicMock()
    mock_client.__enter__.return_value.get.return_value = _mock_response(200, sample)

    with patch("frontend.app._api_client", return_value=mock_client):
        resp = web_client.get("/")

    assert resp.status_code == 200
    assert b"APLIKASI RENTAL MOBIL" in resp.data
    assert b"Budi Santoso" in resp.data


def test_print_view_renders(web_client):
    mock_client = MagicMock()
    mock_client.__enter__.return_value.get.return_value = _mock_response(200, [])

    with patch("frontend.app._api_client", return_value=mock_client):
        resp = web_client.get("/print")

    assert resp.status_code == 200
    assert b"DATA PELANGGAN SEWA MOBIL" in resp.data


def test_input_get_and_post(web_client):
    resp = web_client.get("/input")
    assert resp.status_code == 200
    assert b"Input Data Pelanggan" in resp.data

    mock_client = MagicMock()
    mock_client.__enter__.return_value.post.return_value = _mock_response(201, {"id": 1})

    with patch("frontend.app._api_client", return_value=mock_client):
        resp = web_client.post(
            "/input",
            data={
                "nama": "Siti",
                "jenis_kelamin": "Perempuan",
                "alamat": "Bandung",
                "jenis_kendaraan": "mpv",
                "no_hp": "081299998888",
                "jaminan": "KTP",
                "harga": "RP.600.000",
            },
        )
    assert resp.status_code == 302
    assert resp.headers["Location"].endswith("/")


def test_edit_get_and_post(web_client):
    sample = {
        "id": 1,
        "nama": "Siti",
        "jenis_kelamin": "Perempuan",
        "alamat": "Bandung",
        "jenis_kendaraan": "minibus",
        "no_hp": "081299998888",
        "jaminan": "KTP",
        "harga": "RP.525.000",
    }
    mock_client = MagicMock()
    mock_client.__enter__.return_value.get.return_value = _mock_response(200, sample)
    mock_client.__enter__.return_value.put.return_value = _mock_response(200, sample)

    with patch("frontend.app._api_client", return_value=mock_client):
        resp = web_client.get("/edit/1")
        assert resp.status_code == 200
        assert b"Update Data Pelanggan" in resp.data

        resp_post = web_client.post("/edit/1", data=sample)
        assert resp_post.status_code == 302


def test_delete_redirects(web_client):
    mock_client = MagicMock()
    mock_client.__enter__.return_value.delete.return_value = _mock_response(204)

    with patch("frontend.app._api_client", return_value=mock_client):
        resp = web_client.get("/delete/1")

    assert resp.status_code == 302
    assert resp.headers["Location"].endswith("/")
