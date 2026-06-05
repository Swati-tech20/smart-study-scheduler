# backend/app/main.py
from fastapi import FastAPI, Depends, HTTPException, Header
from sqlalchemy.orm import Session
from . import db, crud, schemas
from .create_tables import init_db
import os
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(title="Smart Study Scheduler (dev)")

# Allow frontend (Vue) to access backend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# create tables automatically if missing
if os.getenv("INIT_DB", "1") == "1":
    init_db()

# Dependency: DB session
def get_db():
    db_s = db.SessionLocal()
    try:
        yield db_s
    finally:
        db_s.close()

# USER SIGNUP
@app.post("/auth/signup", response_model=schemas.UserOut)
def signup(payload: schemas.UserCreate, db: Session = Depends(get_db)):
    if crud.get_user_by_email(db, payload.email):
        raise HTTPException(400, "Email already exists")
    user = crud.create_user(db, payload)
    return user

# USER LOGIN (returns fake token = user id)
@app.post("/auth/login")
def login(payload: schemas.UserCreate, db: Session = Depends(get_db)):
    user = crud.verify_user(db, payload.email, payload.password)
    if not user:
        raise HTTPException(400, "Invalid credentials")
    return {"access_token": str(user.id), "token_type": "bearer"}

# CREATE STUDY SESSION
@app.post("/sessions", response_model=schemas.SessionOut)
def create_session(payload: schemas.SessionCreate, authorization: str = Header(None), db: Session = Depends(get_db)):
    if not authorization or not authorization.startswith("Bearer "):
        raise HTTPException(401, "Missing token")
    token = authorization.split(" ")[1]
    user_id = int(token)
    s = crud.create_session(db, user_id, payload)
    return s
