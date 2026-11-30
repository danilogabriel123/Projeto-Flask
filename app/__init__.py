from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from app.config import Config

# Objeto compartilhado para usar o banco SQLAlchemy na aplicação.
db = SQLAlchemy()

def create_app():
    # Cria a aplicação Flask.
    app = Flask(__name__)
    # Carrega as configurações gerais.
    app.config.from_object(Config)

    # Conecta o SQLAlchemy à aplicação.
    db.init_app(app)

    # Importa os controladores e seus blueprints.
    from app.controllers.auth_controller import auth_bp
    from app.controllers.user_controller import user_bp
    from app.controllers.admin_controller import admin_bp

    # Registra as rotas separadas por área.
    app.register_blueprint(auth_bp)
    app.register_blueprint(user_bp)
    app.register_blueprint(admin_bp)

    # Entrega a aplicação pronta para executar.
    return app