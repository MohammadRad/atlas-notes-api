from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.db.session import get_db, Base, engine
from app.models.user import User
from app.schemas.auth import LoginRequest, RegisterRequest, Token
from app.security import hash_password, verify_password, create_token
from app.core.config import settings

router = APIRouter()
Base.metadata.create_all(bind=engine)  # demo only

@router.post("/register", response_model=Token)
def register(payload: RegisterRequest, db: Session = Depends(get_db)):
    if db.query(User).filter(User.email == payload.email).first():
        raise HTTPException(status_code=400, detail="Email already registered")
    user = User(email=payload.email, hashed_password=hash_password(payload.password))
    db.add(user); db.commit(); db.refresh(user)
    access = create_token(str(user.id), settings.ACCESS_TOKEN_EXPIRE_MINUTES)
    refresh = create_token(str(user.id), settings.REFRESH_TOKEN_EXPIRE_MINUTES)
    return Token(access_token=access, refresh_token=refresh)

@router.post("/login", response_model=Token)
def login(payload: LoginRequest, db: Session = Depends(get_db)):
    user = db.query(User).filter(User.email == payload.email).first()
    if not user or not verify_password(payload.password, user.hashed_password):
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid credentials")
    access = create_token(str(user.id), settings.ACCESS_TOKEN_EXPIRE_MINUTES)
    refresh = create_token(str(user.id), settings.REFRESH_TOKEN_EXPIRE_MINUTES)
    return Token(access_token=access, refresh_token=refresh)
