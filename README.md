Sistema de Login e Gerenciamento de Usuários com Flask


Descrição do Projeto

Esse projeto é um sistema simples de login e gerenciamento de usuários feito em Flask usando banco de dados SQLite
O usuário pode se cadastrar, fazer login, acessar uma área restrita (dashboard) e sair da conta
As senhas são guardadas com hash seguro
O sistema tem CRUD de usuários, templates com extends e include, tratamento de erros 404 e 500 e CSS simples
Também usa request, redirect, url_for e make_response


Funcionalidades

Autenticação: registro, login, logout e sessão com Flask-Login

CRUD de usuários: criar, listar, editar e excluir, cada usuário só vê seus dados

Páginas de erro 404 e 500 personalizadas

Templates base com blocos reutilizáveis e include de componentes de erro

CSS básico para estilização


Requisitos do Sistema

Python 3.10 ou superior

Dependências no requirements.txt

Dependências principais

Flask==3.1.1
Flask-Login==0.6.3
Werkzeug==3.1.3
Jinja2==3.1.6
blinker==1.9.0
click==8.2.1
colorama==0.4.6
itsdangerous==2.2.0
MarkupSafe==3.0.2


Como Rodar

Clone o repositório

git clone <URL_DO_REPOSITORIO>
cd <NOME_DA_PASTA>

Crie e ative o ambiente virtual

python -m venv venv
venv\Scripts\activate   # Windows
source venv/bin/activate  # Linux/Mac

Instale as dependências

pip install -r requirements.txt

Rode a aplicação

flask run --debug

Acesse no navegador

http://127.0.0.1:5000


Banco de Dados

SQLite (banco.db) é criado automaticamente a partir do banco.sql se não existir

Tabela principal: users

Campos: id (INTEGER, PK), nome (TEXT)


Integrantes e Funções

Lívia Faria – CSS e criação dos templates

Evelyn Ester – Rotas e integração com Flask-Login

Marianne Julia – Configuração do banco SQLite e CRUD






