from contextlib import asynccontextmanager

from fastapi import Depends, FastAPI, HTTPException, status
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session

from backend import crud, models, schemas
from backend.config import settings
from backend.database import Base, engine, get_db


@asynccontextmanager
async def lifespan(_: FastAPI):
    Base.metadata.create_all(bind=engine)
    yield


app = FastAPI(title=settings.app_title, lifespan=lifespan)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/health")
def health_check():
    return {"status": "ok"}


@app.get("/api/rentals", response_model=list[schemas.RentalRead])
def read_rentals(db: Session = Depends(get_db)):
    return crud.list_rentals(db)


@app.get("/api/rentals/{rental_id}", response_model=schemas.RentalRead)
def read_rental(rental_id: int, db: Session = Depends(get_db)):
    rental = crud.get_rental(db, rental_id)
    if rental is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Data tidak ditemukan")
    return rental


@app.post("/api/rentals", response_model=schemas.RentalRead, status_code=status.HTTP_201_CREATED)
def create_rental(payload: schemas.RentalCreate, db: Session = Depends(get_db)):
    return crud.create_rental(db, payload)


@app.put("/api/rentals/{rental_id}", response_model=schemas.RentalRead)
def update_rental(rental_id: int, payload: schemas.RentalUpdate, db: Session = Depends(get_db)):
    rental = crud.get_rental(db, rental_id)
    if rental is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Data tidak ditemukan")
    return crud.update_rental(db, rental, payload)


@app.delete("/api/rentals/{rental_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_rental(rental_id: int, db: Session = Depends(get_db)):
    rental = crud.get_rental(db, rental_id)
    if rental is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Data tidak ditemukan")
    crud.delete_rental(db, rental)
    return None
