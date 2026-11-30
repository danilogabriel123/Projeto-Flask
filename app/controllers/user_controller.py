from flask import Blueprint, render_template, session, redirect, url_for, flash
from app.models.user import User

# Conjunto de rotas gerais do usuário.
user_bp = Blueprint('user', __name__)

# Página inicial pública.
@user_bp.route('/')
def index():
    return render_template('index.html')

# Página privada com os dados do usuário.
@user_bp.route('/perfil')
def perfil():
    # Impede o acesso sem login.
    if 'user_id' not in session:
        flash('Acesso restrito. Efetue o login para continuar.', 'warning')
        return redirect(url_for('auth.login'))

    # Busca o usuário identificado pela sessão.
    usuario = User.query.get(session['user_id'])
    return render_template('perfil.html', usuario=usuario)