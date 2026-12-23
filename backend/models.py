from sqlalchemy import Integer, String, Text
from sqlalchemy.orm import Mapped, mapped_column

from backend.database import Base


class Rental(Base):
    __tablename__ = "tabel_biodata"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True, autoincrement=True)
    nama: Mapped[str] = mapped_column(String(100), nullable=False)
    jenis_kelamin: Mapped[str] = mapped_column(String(20), nullable=False)
    alamat: Mapped[str] = mapped_column(Text, nullable=False)
    jenis_kendaraan: Mapped[str] = mapped_column(String(30), nullable=False)
    no_hp: Mapped[str] = mapped_column(String(20), nullable=False)
    jaminan: Mapped[str] = mapped_column(String(100), nullable=False)
    harga: Mapped[str] = mapped_column(String(30), nullable=False)
