from sqlalchemy import Column, Integer, String, Text, DateTime, ForeignKey
from datetime import datetime, timezone
from app.extensions import Base

class Recipe(Base):
    __tablename__ = "recipes"

    id = Column(Integer, primary_key=True)
    name = Column(String(200))  # nama masakan
    ingredients_needed = Column(Text)  # bahan yang dibutuhkan
    steps = Column(Text)  # langkah-langkah
    cooking_time = Column(String(50))  # waktu masak
    difficulty = Column(String(20))  # tingkat kesulitan
    request_id = Column(Integer, ForeignKey("recipe_requests.id"))
    created_at = Column(DateTime, default=lambda: datetime.now(timezone.utc))