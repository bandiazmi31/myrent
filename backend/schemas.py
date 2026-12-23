from typing import Literal

from pydantic import BaseModel, ConfigDict, Field


JenisKelamin = Literal["Laki-Laki", "Perempuan"]
JenisKendaraan = Literal["pickup", "minibus", "mpv"]


class RentalBase(BaseModel):
    nama: str = Field(..., min_length=1, max_length=100)
    jenis_kelamin: JenisKelamin
    alamat: str = Field(..., min_length=1)
    jenis_kendaraan: JenisKendaraan
    no_hp: str = Field(..., min_length=1, max_length=20)
    jaminan: str = Field(..., min_length=1, max_length=100)
    harga: str = Field(..., min_length=1, max_length=30)


class RentalCreate(RentalBase):
    pass


class RentalUpdate(RentalBase):
    pass


class RentalRead(RentalBase):
    id: int

    model_config = ConfigDict(from_attributes=True)
