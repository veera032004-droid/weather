from sqlalchemy.orm import Session
from backend.db import models
from backend.auth.handler import hash_password
from backend.schemas import UserCreate, CityCreate

# ─── Users ────────────────────────────────────────────────────────────────────
def get_user_by_username(db: Session, username: str):
    return db.query(models.User).filter(models.User.username == username).first()

def get_user_by_email(db: Session, email: str):
    return db.query(models.User).filter(models.User.email == email).first()

def create_user(db: Session, user: UserCreate):
    db_user = models.User(
        username=user.username,
        email=user.email,
        hashed_password=hash_password(user.password)
    )
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user

def update_user_email(db: Session, user_id: int, email: str):
    user = db.query(models.User).filter(models.User.id == user_id).first()
    if user:
        user.email = email
        db.commit()
        db.refresh(user)
    return user

def update_user_password(db: Session, user_id: int, new_password: str):
    user = db.query(models.User).filter(models.User.id == user_id).first()
    if user:
        user.hashed_password = hash_password(new_password)
        db.commit()
    return user


# ─── Search History ───────────────────────────────────────────────────────────
def add_search(db: Session, user_id: int, data: dict):
    entry = models.SearchHistory(
        user_id=user_id,
        city=data.get("city", ""),
        country=data.get("country", ""),
        temperature=data.get("temperature", 0.0),
        condition=data.get("condition", ""),
        unit=data.get("unit", "metric"),
        owm_temp=data.get("owm_temp"),
        open_meteo_temp=data.get("open_meteo_temp"),
        consensus_temp=data.get("consensus_temp"),
        winner_api=data.get("winner_api", "open_meteo"),
        ai_summary=data.get("ai_summary", ""),
        outdoor_score=data.get("outdoor_score", 0),
        risk_level=data.get("risk_level", "Low"),
    )
    db.add(entry)
    db.commit()
    db.refresh(entry)
    return entry

def get_history(db: Session, user_id: int, limit: int = 50):
    return (db.query(models.SearchHistory)
            .filter(models.SearchHistory.user_id == user_id)
            .order_by(models.SearchHistory.searched_at.desc())
            .limit(limit).all())

def delete_history_entry(db: Session, entry_id: int, user_id: int):
    entry = db.query(models.SearchHistory).filter(
        models.SearchHistory.id == entry_id,
        models.SearchHistory.user_id == user_id
    ).first()
    if entry:
        db.delete(entry)
        db.commit()
        return True
    return False

def clear_all_history(db: Session, user_id: int):
    db.query(models.SearchHistory).filter(
        models.SearchHistory.user_id == user_id
    ).delete()
    db.commit()


# ─── Saved Cities ─────────────────────────────────────────────────────────────
def get_saved_cities(db: Session, user_id: int):
    return db.query(models.SavedCity).filter(
        models.SavedCity.user_id == user_id
    ).order_by(models.SavedCity.pinned_at.desc()).all()

def add_saved_city(db: Session, user_id: int, city: CityCreate):
    # Prevent duplicates
    existing = db.query(models.SavedCity).filter(
        models.SavedCity.user_id == user_id,
        models.SavedCity.city == city.city
    ).first()
    if existing:
        return existing
    db_city = models.SavedCity(
        user_id=user_id,
        city=city.city,
        country=city.country,
        condition=city.condition,
        temperature=city.temperature,
        emoji=city.emoji,
    )
    db.add(db_city)
    db.commit()
    db.refresh(db_city)
    return db_city

def delete_saved_city(db: Session, city_id: int, user_id: int):
    city = db.query(models.SavedCity).filter(
        models.SavedCity.id == city_id,
        models.SavedCity.user_id == user_id
    ).first()
    if city:
        db.delete(city)
        db.commit()
        return True
    return False
