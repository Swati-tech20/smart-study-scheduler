# backend/app/crud.py
from sqlalchemy.orm import Session
from . import models, schemas
from passlib.context import CryptContext

pwd_ctx = CryptContext(schemes=["bcrypt"], deprecated="auto")

def get_user_by_email(db: Session, email: str):
    return db.query(models.User).filter(models.User.email == email).first()

def create_user(db: Session, user_in: schemas.UserCreate):
    hashed = pwd_ctx.hash(user_in.password)
    user = models.User(email=user_in.email, password_hash=hashed)
    db.add(user)
    db.commit()
    db.refresh(user)
    return user

def verify_user(db: Session, email: str, password: str):
    u = get_user_by_email(db, email)
    if not u:
        return None
    if not pwd_ctx.verify(password, u.password_hash):
        return None
    return u

def create_session(db: Session, user_id: int, session_in: schemas.SessionCreate):
    s = models.StudySession(user_id=user_id, title=session_in.title, duration_min=session_in.duration_min)
    db.add(s)
    db.commit()
    db.refresh(s)
    return s

def list_sessions(db: Session, user_id: int):
    return db.query(models.StudySession).filter(models.StudySession.user_id == user_id).all()
