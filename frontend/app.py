import os

import httpx
from flask import Flask, flash, redirect, render_template, request, url_for

app = Flask(__name__)
app.secret_key = os.getenv("FLASK_SECRET_KEY", "myrent-dev-secret")
API_BASE_URL = os.getenv("API_BASE_URL", "http://localhost:8000").rstrip("/")


def _api_client() -> httpx.Client:
    return httpx.Client(base_url=API_BASE_URL, timeout=10.0)


@app.route("/")
def index():
    rentals = []
    error = None
    try:
        with _api_client() as client:
            resp = client.get("/api/rentals")
            resp.raise_for_status()
            rentals = resp.json()
    except httpx.HTTPError as exc:
        error = f"Gagal mengambil data dari API: {exc}"
    return render_template("index.html", rentals=rentals, error=error)


@app.route("/print")
def print_view():
    rentals = []
    error = None
    try:
        with _api_client() as client:
            resp = client.get("/api/rentals")
            resp.raise_for_status()
            rentals = resp.json()
    except httpx.HTTPError as exc:
        error = f"Gagal mengambil data dari API: {exc}"
    return render_template("print.html", rentals=rentals, error=error)


@app.route("/input", methods=["GET", "POST"])
def create_rental():
    if request.method == "POST":
        payload = {
            "nama": request.form.get("nama", "").strip(),
            "jenis_kelamin": request.form.get("jenis_kelamin", "Laki-Laki"),
            "alamat": request.form.get("alamat", "").strip(),
            "jenis_kendaraan": request.form.get("jenis_kendaraan", "pickup"),
            "no_hp": request.form.get("no_hp", "").strip(),
            "jaminan": request.form.get("jaminan", "").strip(),
            "harga": request.form.get("harga", "RP.375.000"),
        }
        try:
            with _api_client() as client:
                resp = client.post("/api/rentals", json=payload)
                resp.raise_for_status()
            return redirect(url_for("index"))
        except httpx.HTTPError as exc:
            flash(f"Gagal menyimpan data: {exc}", "error")
            return render_template("input.html", form=payload), 400

    return render_template("input.html", form={})


@app.route("/edit/<int:rental_id>", methods=["GET", "POST"])
def edit_rental(rental_id: int):
    if request.method == "POST":
        payload = {
            "nama": request.form.get("nama", "").strip(),
            "jenis_kelamin": request.form.get("jenis_kelamin", "Laki-Laki"),
            "alamat": request.form.get("alamat", "").strip(),
            "jenis_kendaraan": request.form.get("jenis_kendaraan", "pickup"),
            "no_hp": request.form.get("no_hp", "").strip(),
            "jaminan": request.form.get("jaminan", "").strip(),
            "harga": request.form.get("harga", "RP.375.000"),
        }
        try:
            with _api_client() as client:
                resp = client.put(f"/api/rentals/{rental_id}", json=payload)
                resp.raise_for_status()
            return redirect(url_for("index"))
        except httpx.HTTPError as exc:
            flash(f"Gagal memperbarui data: {exc}", "error")
            payload["id"] = rental_id
            return render_template("edit.html", data=payload), 400

    try:
        with _api_client() as client:
            resp = client.get(f"/api/rentals/{rental_id}")
            if resp.status_code == 404:
                return render_template("not_found.html"), 404
            resp.raise_for_status()
            data = resp.json()
    except httpx.HTTPError as exc:
        flash(f"Gagal mengambil data: {exc}", "error")
        return redirect(url_for("index"))

    return render_template("edit.html", data=data)


@app.route("/delete/<int:rental_id>", methods=["POST", "GET"])
def delete_rental(rental_id: int):
    try:
        with _api_client() as client:
            resp = client.delete(f"/api/rentals/{rental_id}")
            if resp.status_code not in (200, 204, 404):
                resp.raise_for_status()
    except httpx.HTTPError as exc:
        flash(f"Gagal menghapus data: {exc}", "error")
    return redirect(url_for("index"))


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.getenv("PORT", "5000")), debug=True)
