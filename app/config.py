import os
from dotenv import load_dotenv
from pathlib import Path

# Cari file .env dari root proyek
BASE_DIR = Path(__file__).resolve().parent.parent
env_path = BASE_DIR / '.env'

# Load .env file
load_dotenv(dotenv_path=env_path)

class Config:
    APP_PORT = os.getenv("APP_PORT", "5000")
    BASE_URL = os.getenv("LLM_BASE_URL")
    LLM_TOKEN = os.getenv("LLM_TOKEN")
    SQLALCHEMY_DATABASE_URI = f"sqlite:///{BASE_DIR}/db/data.db"
    SQLALCHEMY_TRACK_MODIFICATIONS = False