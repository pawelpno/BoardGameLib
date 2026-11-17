from fastapi import APIRouter, Depends, HTTPException
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session

from app.auth import check_password, create_token, get_current_user, hash_password
from app.database import get_db
from app.models import User
from app.schemas import Token, UserCreate, UserOut

router = APIRouter(prefix="/auth", tags=["auth"])


@router.post("/register", response_model=UserOut, status_code=201)
def register(data: UserCreate, db: Session = Depends(get_db)):
    if "@" not in data.email:
        raise HTTPException(status_code=400, detail="Niepoprawny adres e-mail")
    if len(data.password) < 6:
        raise HTTPException(status_code=400, detail="Hasło musi mieć co najmniej 6 znaków")
    if db.query(User).filter(User.email == data.email).first():
        raise HTTPException(status_code=400, detail="Użytkownik z takim e-mailem już istnieje")

    user = User(
        email=data.email,
        name=data.name,
        password_hash=hash_password(data.password),
        role="klient",
    )
    db.add(user)
    db.commit()
    db.refresh(user)
    return user


@router.post("/login", response_model=Token)
def login(form: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(get_db)):
    user = db.query(User).filter(User.email == form.username).first()
    if user is None or not check_password(form.password, user.password_hash):
        raise HTTPException(status_code=401, detail="Zły e-mail lub hasło")
    return {
        "access_token": create_token(user),
        "token_type": "bearer",
        "role": user.role,
        "name": user.name,
    }


@router.get("/me", response_model=UserOut)
def me(user: User = Depends(get_current_user)):
    return user
