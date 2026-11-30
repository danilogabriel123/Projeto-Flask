from app import db

# Modelo que representa a tabela de usuários.
class User(db.Model):
    __tablename__ = 'usuarios'
    # Identificador único do usuário.
    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    # Dados básicos e permanentes da conta.
    nome = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    senha = db.Column(db.String(120), nullable=False)
    # Define o nível de acesso: comum ou administrador.
    tipo_usuario = db.Column(db.String(20), nullable=False, default='comum')

    def __repr__(self):
        # Exibe o usuário pelo e-mail em diagnósticos.
        return f'<User {self.email}>'