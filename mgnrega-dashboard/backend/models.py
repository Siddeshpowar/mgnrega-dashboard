# models.py
import os
from sqlalchemy import create_engine, Column, Integer, String, Date, JSON, DateTime, func
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

DB_URL = os.getenv("DATABASE_URL", "postgresql://postgres:postgres@db:5432/mgnrega")
engine = create_engine(DB_URL, echo=False, future=True)
SessionLocal = sessionmaker(bind=engine, autoflush=False)
Base = declarative_base()

class District(Base):
    __tablename__ = "districts"
    id = Column(Integer, primary_key=True, index=True)
    state = Column(String, index=True)
    district_code = Column(String, unique=True, index=True)
    name_en = Column(String)
    name_local = Column(String)  # Marathi name
    geojson = Column(JSON, nullable=True)

class Snapshot(Base):
    __tablename__ = "snapshots"
    id = Column(Integer, primary_key=True, index=True)
    district_id = Column(Integer, index=True)
    month = Column(String, index=True)  # e.g., "2025-06"
    fetched_at = Column(DateTime, server_default=func.now())
    metrics = Column(JSON)  # JSON blob with all API metrics
