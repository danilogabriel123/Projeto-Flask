from flask import Blueprint, render_template, session, redirect, url_for, flash
from app.models.user import User

# Conjunto de rotas administrativas.
admin_bp = Blueprint('admin', __name__)

# Lista todos os usuários cadastrados.
@admin_bp.route('/admin/usuarios')
def lista_usuarios():
    # Exige que o usuário esteja autenticado.
    if 'user_id' not in session:
        flash('Efetue o login primeiro.', 'warning')
        return redirect(url_for('auth.login'))

    # Permite o acesso somente para administradores.
    if session.get('user_tipo') != 'admin':
        flash('Acesso negado! Recurso exclusivo para administradores.', 'danger')
        return redirect(url_for('user.index'))

    # Consulta os usuários e envia a lista ao template.
    usuarios = User.query.all()
    return render_template('admin_lista.html', usuarios=usuarios)