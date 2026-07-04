import os
from dotenv import load_dotenv

load_dotenv()

class Settings:
    OWM_API_KEY: str                = os.getenv("OWM_API_KEY", "")
    SECRET_KEY: str                 = os.getenv("SECRET_KEY", "supersecretjwtkey2026")
    ALGORITHM: str                  = os.getenv("ALGORITHM", "HS256")
    ACCESS_TOKEN_EXPIRE_MINUTES: int= int(os.getenv("ACCESS_TOKEN_EXPIRE_MINUTES", "10080"))
    OLLAMA_URL: str                 = os.getenv("OLLAMA_URL", "http://localhost:11434")
    OLLAMA_MODEL: str               = os.getenv("OLLAMA_MODEL", "llama3.1")
    DATABASE_URL: str               = os.getenv("DATABASE_URL", "sqlite:///./weather.db")
    BACKEND_URL: str                = os.getenv("BACKEND_URL", "http://localhost:8000")

settings = Settings()
