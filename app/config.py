import os
from dotenv import load_dotenv

# Carrega variáveis definidas no arquivo .env.
load_dotenv()

class Config:
    # Chave usada para proteger dados da sessão.
    SECRET_KEY = os.getenv('SECRET_KEY', 'default_fallback_key')
    # Endereço de conexão com o banco de dados.
    SQLALCHEMY_DATABASE_URI = os.getenv('DATABASE_URL')
    # Desativa avisos desnecessários sobre alterações no banco.
    SQLALCHEMY_TRACK_MODIFICATIONS = False