from flask import Blueprint, request, jsonify
from app.services.recipe_service import (
    create_recipe, get_all_recipes, get_recipe_detail, delete_recipe
)

recipe_bp = Blueprint("recipe", __name__)

@recipe_bp.route("/recipes/generate", methods=["POST"])
def generate():
    """Generate resep baru dari bahan-bahan"""
    data = request.get_json()
    
    ingredients = data.get("ingredients", "").strip()
    cuisine_type = data.get("cuisine_type", "").strip()
    portions = data.get("portions")
    
    # Validasi
    if not ingredients:
        return jsonify({"error": "Bahan-bahan tidak boleh kosong! 🍳"}), 400
    
    if not cuisine_type:
        return jsonify({"error": "Jenis masakan harus dipilih! 🍜"}), 400
    
    if not portions or portions < 1:
        return jsonify({"error": "Jumlah porsi minimal 1! 👨‍🍳"}), 400
    
    if portions > 10:
        return jsonify({"error": "Jumlah porsi maksimal 10! (dapur tidak sebesar itu~ 🤣)"}), 400
    
    try:
        result = create_recipe(ingredients, cuisine_type, portions)
        return jsonify({"success": True, "data": result})
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@recipe_bp.route("/recipes", methods=["GET"])
def get_recipes():
    """Ambil semua resep dengan paginasi"""
    page = request.args.get("page", 1, type=int)
    per_page = request.args.get("per_page", 20, type=int)
    
    data = get_all_recipes(page=page, per_page=per_page)
    return jsonify(data)

@recipe_bp.route("/recipes/<int:recipe_id>", methods=["GET"])
def get_recipe(recipe_id):
    """Ambil detail resep"""
    data = get_recipe_detail(recipe_id)
    if not data:
        return jsonify({"error": "Resep tidak ditemukan 😢"}), 404
    return jsonify(data)

@recipe_bp.route("/recipes/<int:recipe_id>", methods=["DELETE"])
def delete_recipe_by_id(recipe_id):
    """Hapus resep"""
    try:
        success = delete_recipe(recipe_id)
        if not success:
            return jsonify({"error": "Resep tidak ditemukan"}), 404
        return jsonify({"success": True, "message": "Resep berhasil dihapus! 🗑️"})
    except Exception as e:
        return jsonify({"error": str(e)}), 500