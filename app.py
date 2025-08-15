from flask import Flask, render_template, request, redirect, url_for, flash, session, make_response
from flask_login import LoginManager, login_required, login_user, logout_user, current_user, UserMixin
import sqlite3
from werkzeug.security import generate_password_hash, check_password_hash

DATABASE='banco.sql'
conn = sqlite3.connect('banco.db')

with open(DATABASE) as f:
    conn.executescript(f.read())

conn.commit()
conn.close()

login_manager = LoginManager() 
app = Flask(__name__)
app.secret_key = 'guilherme'
login_manager.init_app(app)

class User(UserMixin):
    def __init__(self, id, nome, senha):
        self.id = id
        self.nome = nome
        self.senha = senha

    @classmethod
    def get(cls, user_id):
        conn = sqlite3.connect('banco.db')
        conn.row_factory = sqlite3.Row
        res = conn.execute("SELECT * FROM users WHERE id=?", (user_id,))
        usuario = res.fetchone()
        conn.close()
        if usuario:
            return User(usuario['id'], usuario['nome'], usuario['senha'])
        return None

@login_manager.user_loader
def load_user(user_id):
    return User.get(user_id)

@app.route('/')
def index():
    if 'usuarios' not in session:
        usuarios = {}
        session['usuarios'] = usuarios
    return render_template('index.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == "POST":
        email = request.form['email']
        senha = request.form['senha']

        # conectar ao banco
        conn = sqlite3.connect('banco.db')
        conn.row_factory = sqlite3.Row
        res = conn.execute("SELECT * FROM users WHERE nome=?", (email,))
        usuario = res.fetchone()
        conn.close()

        if usuario and check_password_hash(usuario['senha'], senha):
            # criar objeto User para Flask-Login
            user = User(usuario['id'], usuario['nome'], usuario['senha'])
            login_user(user)

            # criar resposta com cookie
            resp = make_response(redirect(url_for('dash')))
            resp.set_cookie('nome', user.nome)
            return resp

        flash('Erro: usuário ou senha inválidos', category='error')
        return redirect(url_for('login'))

    return render_template('login.html')


@app.route('/register', methods=['GET','POST'])
def register():
    if request.method == "POST":
        nome = request.form['email']
        senha = request.form['senha']
        senha_hash = generate_password_hash(senha)

        conn = sqlite3.connect('banco.db')
        conn.row_factory = sqlite3.Row

        res = conn.execute("SELECT * FROM users WHERE nome=?", (nome,))
        usuario_existente = res.fetchone()

        if usuario_existente:
            conn.close()
            flash('Erro: usuário já existe', category='error')
            return redirect(url_for('register'))

        conn.execute("INSERT INTO users (nome, senha) VALUES (?, ?)", (nome, senha_hash))
        conn.commit()

        res = conn.execute("SELECT * FROM users WHERE nome=?", (nome,))
        usuario_novo = res.fetchone()
        conn.close()

        user = User(usuario_novo['id'], usuario_novo['nome'], usuario_novo['senha'])
        login_user(user)

        resp = make_response(redirect(url_for('dash')))
        resp.set_cookie('nome', user.nome)
        return resp

    return render_template('register.html')


@app.route('/dash')
@login_required
def dash():
    return render_template('dashboard.html')

@app.route('/usuarios')
@login_required
def listar_usuarios():
    conn = sqlite3.connect('banco.db')
    conn.row_factory = sqlite3.Row
    res = conn.execute("SELECT * FROM users WHERE nome = ?", (current_user.nome,))
    usuarios = res.fetchall()
    conn.close()
    return render_template('usuarios.html', usuarios=usuarios)

@app.route('/usuarios/novo', methods=['GET','POST'])
@login_required
def novo_usuario():
    if request.method == 'POST':
        nome = request.form['nome']
        senha_hash = generate_password_hash(request.form['senha'])
        conn = sqlite3.connect('banco.db')
        conn.execute("INSERT INTO users (nome, senha) VALUES (?, ?)", (nome, senha_hash))
        conn.commit()
        conn.close()
        flash('Usuário criado com sucesso', category='success')
        return redirect(url_for('listar_usuarios'))
    return render_template('novo_usuario.html')

@app.route('/usuarios/editar/<int:id>', methods=['GET','POST'])
@login_required
def editar_usuario(id):
    conn = sqlite3.connect('banco.db')
    conn.row_factory = sqlite3.Row
    res = conn.execute("SELECT * FROM users WHERE id=?", (id,))
    usuario = res.fetchone()
    
    if request.method == 'POST':
        novo_nome = request.form['nome']
        conn.execute("UPDATE users SET nome=? WHERE id=?", (novo_nome, id))
        conn.commit()
        conn.close()
        flash('Usuário atualizado', category='success')
        return redirect(url_for('listar_usuarios'))

    conn.close()
    return render_template('editar_usuario.html', usuario=usuario)

@app.route('/usuarios/excluir/<int:id>')
@login_required
def excluir_usuario(id):
    conn = sqlite3.connect('banco.db')
    conn.execute("DELETE FROM users WHERE id=?", (id,))
    conn.commit()
    conn.close()
    flash('Usuário excluído', category='success')
    return redirect(url_for('listar_usuarios'))


@app.route('/logout', methods=['POST'])
@login_required
def logout():

    logout_user()

    return redirect(url_for('index'))

@app.errorhandler(404)
def pagina_nao_encontrada(e):
    return render_template('404.html'), 404

@app.errorhandler(500)
def erro_interno(e):
    return render_template('500.html'), 500
