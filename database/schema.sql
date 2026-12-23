-- PostgreSQL schema for MyRent (Aplikasi Rental Mobil)

CREATE TABLE IF NOT EXISTS tabel_biodata (
    id SERIAL PRIMARY KEY,
    nama VARCHAR(100) NOT NULL,
    jenis_kelamin VARCHAR(20) NOT NULL CHECK (jenis_kelamin IN ('Laki-Laki', 'Perempuan')),
    alamat TEXT NOT NULL,
    jenis_kendaraan VARCHAR(30) NOT NULL CHECK (jenis_kendaraan IN ('pickup', 'minibus', 'mpv')),
    no_hp VARCHAR(20) NOT NULL,
    jaminan VARCHAR(100) NOT NULL,
    harga VARCHAR(30) NOT NULL
);

INSERT INTO tabel_biodata (nama, jenis_kelamin, alamat, jenis_kendaraan, no_hp, jaminan, harga)
SELECT 'Andi Sholihin', 'Laki-Laki', 'Surabaya', 'mpv', '081234567890', 'KTP', 'RP.600.000'
WHERE NOT EXISTS (SELECT 1 FROM tabel_biodata);
