"""
database.py
───────────
SQLAlchemy engine setup and session factory.

All database access in this project goes through the session yielded
by `get_db` (imported from dependencies.py).  This module is kept
intentionally thin so that swapping databases requires only changing
DATABASE_URL in .env.
"""

from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker

from config import settings

# ── Engine ────────────────────────────────────────────────────────────────────
# pool_pre_ping=True: test connections before handing them out, which avoids
# "MySQL has gone away" errors after long idle periods.
engine = create_engine(
    settings.DATABASE_URL,
    pool_pre_ping=True,
    echo=False,          # Set True to log every SQL statement (dev only)
)

# ── Session factory ───────────────────────────────────────────────────────────
# autocommit=False + autoflush=False → we control commits explicitly.
SessionLocal = sessionmaker(
    bind=engine,
    autocommit=False,
    autoflush=False,
)

# ── Declarative base ──────────────────────────────────────────────────────────
# All ORM model classes inherit from this Base.
Base = declarative_base()
