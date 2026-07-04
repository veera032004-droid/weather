from sqlalchemy import Column, Integer, String, Float, Boolean, DateTime, ForeignKey, Text
from sqlalchemy.orm import relationship
from datetime import datetime
from backend.db.database import Base

class User(Base):
    __tablename__ = "users"
    id             = Column(Integer, primary_key=True, index=True)
    username       = Column(String, unique=True, index=True, nullable=False)
    email          = Column(String, unique=True, index=True, nullable=False)
    hashed_password= Column(String, nullable=False)
    created_at     = Column(DateTime, default=datetime.utcnow)
    is_active      = Column(Boolean, default=True)
    searches       = relationship("SearchHistory", back_populates="user", cascade="all, delete")
    saved_cities   = relationship("SavedCity",     back_populates="user", cascade="all, delete")

class SearchHistory(Base):
    __tablename__ = "search_history"
    id              = Column(Integer, primary_key=True, index=True)
    user_id         = Column(Integer, ForeignKey("users.id"), nullable=False)
    city            = Column(String, nullable=False)
    country         = Column(String, default="")
    temperature     = Column(Float)
    condition       = Column(String)
    unit            = Column(String, default="metric")
    owm_temp        = Column(Float, nullable=True)
    open_meteo_temp = Column(Float, nullable=True)
    consensus_temp  = Column(Float, nullable=True)
    winner_api      = Column(String, default="open_meteo")
    ai_summary      = Column(Text, default="")
    outdoor_score   = Column(Integer, default=0)
    risk_level      = Column(String, default="Low")
    searched_at     = Column(DateTime, default=datetime.utcnow)
    user            = relationship("User", back_populates="searches")

class SavedCity(Base):
    __tablename__ = "saved_cities"
    id          = Column(Integer, primary_key=True, index=True)
    user_id     = Column(Integer, ForeignKey("users.id"), nullable=False)
    city        = Column(String, nullable=False)
    country     = Column(String, default="")
    condition   = Column(String, default="")
    temperature = Column(Float, default=0.0)
    emoji       = Column(String, default="🌤️")
    pinned_at   = Column(DateTime, default=datetime.utcnow)
    user        = relationship("User", back_populates="saved_cities")
