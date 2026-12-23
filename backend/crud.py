from sqlalchemy import select
from sqlalchemy.orm import Session

from backend.models import Rental
from backend.schemas import RentalCreate, RentalUpdate


def list_rentals(db: Session) -> list[Rental]:
    stmt = select(Rental).order_by(Rental.id.asc())
    return list(db.scalars(stmt).all())


def get_rental(db: Session, rental_id: int) -> Rental | None:
    return db.get(Rental, rental_id)


def create_rental(db: Session, payload: RentalCreate) -> Rental:
    rental = Rental(**payload.model_dump())
    db.add(rental)
    db.commit()
    db.refresh(rental)
    return rental


def update_rental(db: Session, rental: Rental, payload: RentalUpdate) -> Rental:
    for field, value in payload.model_dump().items():
        setattr(rental, field, value)
    db.commit()
    db.refresh(rental)
    return rental


def delete_rental(db: Session, rental: Rental) -> None:
    db.delete(rental)
    db.commit()
