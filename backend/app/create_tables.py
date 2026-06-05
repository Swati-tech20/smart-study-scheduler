# backend/app/create_tables.py
from .db import engine, Base
from . import models

def init_db():
    Base.metadata.create_all(bind=engine)

if __name__ == "__main__":
    init_db()
    print("Tables created")
