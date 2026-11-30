# Importa a aplicação criada pelo pacote app.
from app import create_app, db

# Cria uma instância da aplicação Flask.
app = create_app()

if __name__ == '__main__':
    # Cria as tabelas no banco antes de iniciar o servidor.
    with app.app_context():
        db.create_all()

    # Inicia o servidor em modo de desenvolvimento.
    app.run(debug=True)