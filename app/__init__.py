from flask import Flask, send_from_directory
from flask_cors import CORS
from app.extensions import Base, engine
from app.routes.recipe_routes import recipe_bp

def create_app():
    app = Flask(__name__, static_folder="../static", static_url_path="")
    CORS(app)
    
    # Buat tabel database
    Base.metadata.create_all(bind=engine)
    
    # Register blueprint
    app.register_blueprint(recipe_bp)
    
    @app.route("/")
    def index():
        return send_from_directory(app.static_folder, "index.html")
    
    return app