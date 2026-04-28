from sqlalchemy import Column, Integer, String, DateTime
from datetime import datetime
from app.extensions import Base

class RecipeRequest(Base):
    __tablename__ = "recipe_requests"

    id = Column(Integer, primary_key=True)
    ingredients = Column(String(500))  # bahan-bahan (dipisah koma)
    cuisine_type = Column(String(50))  # jenis masakan
    portions = Column(Integer)  # jumlah porsi
    created_at = Column(DateTime, default=datetime.utcnow)