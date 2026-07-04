"""
FastAPI Backend — Weather Activity Advisor
All routes: Auth, Weather, History, Cities
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from datetime import datetime
from fastapi import FastAPI, Depends, HTTPException, status
from fastapi.middleware.cors import CORSMiddleware
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session

from backend.config import settings
from backend.db.database import get_db, init_db
from backend.db import crud
from backend.auth.handler import (
    verify_password, create_access_token, get_current_user
)
from backend.schemas import (
    UserCreate, UserOut, Token, UserUpdate,
    WeatherResponse, HistoryOut, CityCreate, CityOut,
)
from backend.agents import weather_fetcher, api_comparator, intelligence, activity_planner, response_generator


def _model_dump(model):
    if hasattr(model, "model_dump"):
        return model.model_dump()
    if hasattr(model, "dict"):
        return model.dict()
    return model


def _to_user_out(user):
    if hasattr(UserOut, "model_validate"):
        return UserOut.model_validate(user)
    return UserOut.from_orm(user)

app = FastAPI(title="Weather Activity Advisor API", version="2.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.on_event("startup")
def startup():
    init_db()
    print("[API] Database initialised")

# ══════════════════════════════════════════════════════════
# AUTH ROUTES
# ══════════════════════════════════════════════════════════
@app.post("/api/auth/register", response_model=UserOut, status_code=201)
def register(user: UserCreate, db: Session = Depends(get_db)):
    if crud.get_user_by_username(db, user.username):
        raise HTTPException(400, "Username already taken")
    if crud.get_user_by_email(db, user.email):
        raise HTTPException(400, "Email already registered")
    return crud.create_user(db, user)

@app.post("/api/auth/login", response_model=Token)
def login(form: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(get_db)):
    user = crud.get_user_by_username(db, form.username)
    if not user or not verify_password(form.password, user.hashed_password):
        raise HTTPException(status_code=401, detail="Invalid credentials")
    token = create_access_token({"sub": user.username})
    return Token(
        access_token=token,
        token_type="bearer",
        user=_to_user_out(user),
    )

@app.get("/api/auth/me", response_model=UserOut)
def me(current_user=Depends(get_current_user)):
    return current_user

@app.put("/api/auth/profile", response_model=UserOut)
def update_profile(
    update: UserUpdate,
    current_user=Depends(get_current_user),
    db: Session = Depends(get_db),
):
    if update.email:
        crud.update_user_email(db, current_user.id, update.email)
    if update.password:
        crud.update_user_password(db, current_user.id, update.password)
    db.refresh(current_user)
    return current_user


# ══════════════════════════════════════════════════════════
# WEATHER ROUTES
# ══════════════════════════════════════════════════════════
async def run_pipeline(city: str, unit: str) -> dict:
    """Execute all 5 agents sequentially."""
    data = await weather_fetcher.run(city, unit)
    data = api_comparator.run(data)
    data = intelligence.run(data)
    data = activity_planner.run(data)
    data = await response_generator.run(data)
    data["searched_at"] = datetime.utcnow()
    return data

@app.get("/api/weather/search")
async def search_weather(
    city: str,
    unit: str = "metric",
    current_user=Depends(get_current_user),
    db: Session = Depends(get_db),
):
    try:
        data = await run_pipeline(city, unit)
    except ValueError as e:
        raise HTTPException(404, str(e))
    except Exception as e:
        raise HTTPException(500, f"Pipeline error: {e}")

    # Persist to history
    consensus = data["consensus"]
    scores    = data["scores"]
    crud.add_search(db, current_user.id, {
        "city":           data["city"],
        "country":        data["country"],
        "temperature":    consensus.temperature,
        "condition":      consensus.condition,
        "unit":           unit,
        "owm_temp":       data["owm"].temperature if data.get("owm") else None,
        "open_meteo_temp":data["open_meteo"].temperature,
        "consensus_temp": consensus.temperature,
        "winner_api":     data["comparison"].winner,
        "ai_summary":     data["ai_summary"],
        "outdoor_score":  scores.outdoor,
        "risk_level":     scores.risk_level,
    })

    return _serialize(data)

@app.get("/api/weather/compare")
async def compare_apis(
    city: str,
    unit: str = "metric",
    current_user=Depends(get_current_user),
):
    """Return raw comparison data without full pipeline."""
    try:
        data = await weather_fetcher.run(city, unit)
        data = api_comparator.run(data)
    except ValueError as e:
        raise HTTPException(404, str(e))
    return {
        "city": data["city"],
        "country": data["country"],
        "owm": _model_dump(data["owm"]) if data.get("owm") else None,
        "open_meteo": _model_dump(data["open_meteo"]),
        "comparison": _model_dump(data["comparison"]),
        "consensus": _model_dump(data["consensus"]),
    }


# ══════════════════════════════════════════════════════════
# HISTORY ROUTES
# ══════════════════════════════════════════════════════════
@app.get("/api/history", response_model=list[HistoryOut])
def get_history(current_user=Depends(get_current_user), db: Session = Depends(get_db)):
    return crud.get_history(db, current_user.id)

@app.delete("/api/history/{entry_id}")
def delete_history(entry_id: int, current_user=Depends(get_current_user), db: Session = Depends(get_db)):
    if not crud.delete_history_entry(db, entry_id, current_user.id):
        raise HTTPException(404, "Entry not found")
    return {"detail": "Deleted"}

@app.delete("/api/history")
def clear_history(current_user=Depends(get_current_user), db: Session = Depends(get_db)):
    crud.clear_all_history(db, current_user.id)
    return {"detail": "History cleared"}


# ══════════════════════════════════════════════════════════
# SAVED CITIES ROUTES
# ══════════════════════════════════════════════════════════
@app.get("/api/cities", response_model=list[CityOut])
def get_cities(current_user=Depends(get_current_user), db: Session = Depends(get_db)):
    return crud.get_saved_cities(db, current_user.id)

@app.post("/api/cities", response_model=CityOut, status_code=201)
def add_city(city: CityCreate, current_user=Depends(get_current_user), db: Session = Depends(get_db)):
    return crud.add_saved_city(db, current_user.id, city)

@app.delete("/api/cities/{city_id}")
def delete_city(city_id: int, current_user=Depends(get_current_user), db: Session = Depends(get_db)):
    if not crud.delete_saved_city(db, city_id, current_user.id):
        raise HTTPException(404, "City not found")
    return {"detail": "Removed"}


# ══════════════════════════════════════════════════════════
# HEALTH CHECK
# ══════════════════════════════════════════════════════════
@app.get("/api/health")
def health():
    return {"status": "ok", "version": "2.0"}


def _serialize(data: dict) -> dict:
    """Convert Pydantic v1 objects to JSON-serialisable dicts."""
    def conv(v):
        if hasattr(v, "model_dump"):
            return v.model_dump()
        if hasattr(v, "dict"):
            return v.dict()
        if isinstance(v, list):
            return [conv(i) for i in v]
        if isinstance(v, datetime):
            return v.isoformat()
        return v
    return {k: conv(v) for k, v in data.items()}
