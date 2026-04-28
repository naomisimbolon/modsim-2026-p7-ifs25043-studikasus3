from app.extensions import SessionLocal
from app.models.recipe_request import RecipeRequest
from app.models.recipe import Recipe
from app.services.llm_service import generate_from_llm
from app.utils.parser import parse_llm_response

def create_recipe(ingredients: str, cuisine_type: str, portions: int):
    """Generate resep baru dari bahan-bahan yang diberikan"""
    session = SessionLocal()
    try:
        # Prompt yang tegas - LARANG KATA ALAY
        prompt = f"""Anda adalah koki profesional. Buatkan resep masakan dalam format JSON di bawah ini.

PENTING: 
- DILARANG menggunakan kata-kata alay, lebay, atau berlebihan seperti "yuhuu", "ceile", "mantap jiwa", "dijamin nagih", "galau", "bestie", dll.
- DILARANG menggunakan emoji berlebihan.
- Gunakan bahasa Indonesia yang BAKU, jelas, dan profesional.
- Langkah-langkah harus jelas dan mudah diikuti.
- Tidak perlu bercanda atau gaya bicara anak muda.

INPUT:
- Bahan-bahan: {ingredients}
- Jenis masakan: {cuisine_type}
- Jumlah porsi: {portions}

Format JSON yang harus dikembalikan (HANYA JSON, tanpa teks lain):
{{
  "recipe": {{
    "name": "Nama masakan",
    "ingredients_needed": "Bahan-bahan yang dibutuhkan (format list dengan tanda - di setiap baris)",
    "steps": "Langkah-langkah memasak (format nomor 1, 2, 3... setiap langkah di baris baru)",
    "cooking_time": "Perkiraan waktu masak (contoh: 30 menit)",
    "difficulty": "Tingkat kesulitan (Mudah/Sedang/Sulit)"
  }}
}}

Kembalikan HANYA JSON, tanpa kata pembuka atau penutup.
"""
        
        result = generate_from_llm(prompt)
        recipe_data = parse_llm_response(result)
        
        req_log = RecipeRequest(
            ingredients=ingredients,
            cuisine_type=cuisine_type,
            portions=portions
        )
        session.add(req_log)
        session.commit()
        
        recipe = Recipe(
            name=recipe_data.get("name", "Resep Masakan"),
            ingredients_needed=recipe_data.get("ingredients_needed", ""),
            steps=recipe_data.get("steps", ""),
            cooking_time=recipe_data.get("cooking_time", "30 menit"),
            difficulty=recipe_data.get("difficulty", "Mudah"),
            request_id=req_log.id
        )
        session.add(recipe)
        session.commit()
        
        return {
            "id": recipe.id,
            "name": recipe.name,
            "ingredients_needed": recipe.ingredients_needed,
            "steps": recipe.steps,
            "cooking_time": recipe.cooking_time,
            "difficulty": recipe.difficulty,
            "portions": portions,
            "cuisine_type": cuisine_type
        }
    
    except Exception as e:
        session.rollback()
        raise e
    finally:
        session.close()

def get_all_recipes(page: int = 1, per_page: int = 20):
    session = SessionLocal()
    try:
        query = session.query(Recipe).order_by(Recipe.id.desc())
        total = query.count()
        data = query.offset((page - 1) * per_page).limit(per_page).all()
        
        result = [
            {
                "id": r.id,
                "name": r.name,
                "cooking_time": r.cooking_time,
                "difficulty": r.difficulty,
                "created_at": r.created_at.isoformat()
            }
            for r in data
        ]
        
        return {
            "page": page,
            "per_page": per_page,
            "total": total,
            "total_pages": (total + per_page - 1) // per_page if total > 0 else 0,
            "data": result
        }
    finally:
        session.close()

def get_recipe_detail(recipe_id: int):
    session = SessionLocal()
    try:
        recipe = session.query(Recipe).filter(Recipe.id == recipe_id).first()
        if not recipe:
            return None
        
        return {
            "id": recipe.id,
            "name": recipe.name,
            "ingredients_needed": recipe.ingredients_needed,
            "steps": recipe.steps,
            "cooking_time": recipe.cooking_time,
            "difficulty": recipe.difficulty,
            "created_at": recipe.created_at.isoformat()
        }
    finally:
        session.close()

def delete_recipe(recipe_id: int):
    session = SessionLocal()
    try:
        recipe = session.query(Recipe).filter(Recipe.id == recipe_id).first()
        if not recipe:
            return False
        session.delete(recipe)
        session.commit()
        return True
    except Exception as e:
        session.rollback()
        raise e
    finally:
        session.close()