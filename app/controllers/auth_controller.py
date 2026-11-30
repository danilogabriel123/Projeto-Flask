from flask import Blueprint, render_template, request, redirect, url_for, flash, session
from app.models.user import User
from app import db

# Conjunto de rotas relacionadas à autenticação.
auth_bp = Blueprint('auth', __name__)

# Cadastra uma nova conta.
@auth_bp.route('/cadastro', methods=['GET', 'POST'])
def cadastro():
    if request.method == 'POST':
        # Lê os dados enviados pelo formulário.
        nome = request.form.get('nome')
        email = request.form.get('email')
        senha = request.form.get('senha')

        # Impede o cadastro com um e-mail já utilizado.
        user_exists = User.query.filter_by(email=email).first()
        if user_exists:
            flash('E-mail já cadastrado no sistema.', 'danger')
            return redirect(url_for('auth.cadastro'))

        # Cria e salva o usuário comum.
        novo_usuario = User(nome=nome, email=email, senha=senha, tipo_usuario='comum')
        db.session.add(novo_usuario)
        db.session.commit()

        # Orienta o usuário a entrar após o cadastro.
        flash('Conta criada com sucesso! Faça seu login.', 'success')
        return redirect(url_for('auth.login'))

    # Exibe o formulário em acessos por GET.
    return render_template('cadastro.html')

# Autentica o usuário existente.
@auth_bp.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        # Obtém as credenciais enviadas.
        email = request.form.get('email')
        senha = request.form.get('senha')

        # Busca um usuário com e-mail e senha informados.
        user = User.query.filter_by(email=email, senha=senha).first()
        if user:
            # Guarda os dados principais na sessão.
            session['user_id'] = user.id
            session['user_nome'] = user.nome
            session['user_tipo'] = user.tipo_usuario
            flash(f'Bem-vindo(a), {user.nome}!', 'success')
            return redirect(url_for('user.index'))
        else:
            # Informa que as credenciais não são válidas.
            flash('Credenciais inválidas. Verifique seu e-mail e senha.', 'danger')

    # Exibe o formulário em acessos por GET.
    return render_template('login.html')

# Finaliza a sessão atual.
@auth_bp.route('/logout')
def logout():
    # Remove todos os dados da sessão.
    session.clear()
    flash('Sessão encerrada com sucesso.', 'info')
    return redirect(url_for('auth.login'))