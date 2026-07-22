"""
Database connection setup (PostgreSQL via SQLAlchemy).

Set the DATABASE_URL environment variable, e.g.:
    export DATABASE_URL="postgresql://user:password@localhost:5432/delivery_db"

If it's not set, falls back to a local SQLite file so the project still runs
out of the box for quick testing -- swap DATABASE_URL to Postgres for the
real deployment.
"""
import os
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./delivery_dev.db")

connect_args = {"check_same_thread": False} if DATABASE_URL.startswith("sqlite") else {}

engine = create_engine(DATABASE_URL, connect_args=connect_args)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()


def get_db():
    """FastAPI dependency that yields a DB session and closes it afterward."""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
