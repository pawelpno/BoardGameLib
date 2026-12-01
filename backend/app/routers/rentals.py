from datetime import datetime

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.orm import Session

from app.auth import get_current_user
from app.database import get_db
from app.models import Copy, Game, Rental, User
from app.schemas import RentalOut

router = APIRouter(prefix="/rentals", tags=["rentals"])


@router.post("/reserve/{game_id}", response_model=RentalOut, status_code=201)
def reserve(game_id: int, db: Session = Depends(get_db), user: User = Depends(get_current_user)):
    game = db.get(Game, game_id)
    if game is None:
        raise HTTPException(status_code=404, detail="Nie znaleziono gry")

    copy = db.query(Copy).filter(Copy.game_id == game_id, Copy.available == True).first()
    if copy is None:
        raise HTTPException(status_code=400, detail="Brak wolnych egzemplarzy tej gry")

    rental = Rental(user_id=user.id, copy_id=copy.id, status="zarezerwowana", reserved_at=datetime.now())
    try:
        copy.available = False
        db.add(rental)
        db.commit()
    except SQLAlchemyError:
        db.rollback()
        raise HTTPException(status_code=500, detail="Błąd zapisu do bazy danych")
    db.refresh(rental)
    return rental


@router.get("/my", response_model=list[RentalOut])
def my_rentals(db: Session = Depends(get_db), user: User = Depends(get_current_user)):
    return db.query(Rental).filter(Rental.user_id == user.id).order_by(Rental.id.desc()).all()


@router.post("/{rental_id}/cancel", response_model=RentalOut)
def cancel(rental_id: int, db: Session = Depends(get_db), user: User = Depends(get_current_user)):
    rental = db.get(Rental, rental_id)
    if rental is None:
        raise HTTPException(status_code=404, detail="Nie znaleziono rezerwacji")
    if rental.user_id != user.id and user.role != "pracownik":
        raise HTTPException(status_code=403, detail="To nie jest Twoja rezerwacja")
    if rental.status != "zarezerwowana":
        raise HTTPException(status_code=400, detail="Można anulować tylko aktywną rezerwację")

    try:
        rental.status = "anulowana"
        rental.copy.available = True
        db.commit()
    except SQLAlchemyError:
        db.rollback()
        raise HTTPException(status_code=500, detail="Błąd zapisu do bazy danych")
    db.refresh(rental)
    return rental
