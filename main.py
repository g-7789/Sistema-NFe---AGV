#importa as bibliotecas necessarias do Flask e Python
#Flask é o principal responsavel por fazer a ponte entre html e python
#assim o código em python consegue interagir com o front-end da pagina web (sla, nao sei explicar)
from flask import Flask, render_template, request, redirect, url_for
import string

app = Flask(__name__) #cria uma instacia de Flask (isso inicializa o aplicativo web)

dados_usuarios = {}

def verificar_senha_user(senha):
    numeros = any(char in string.digits for char in senha)
    letras = any(char in string.ascii_letters for char in senha)
    simbolos = any(char in string.punctuation for char in senha)
    letra_maiuscula = any(char in string.ascii_uppercase for char in senha)
    return numeros and letras and simbolos and letra_maiuscula

@app.route("/login_conta_existente", methods=["GET", "POST"])
def login_conta_existente():
    mensagem = ""
    if request.method == "POST":
        nome_cadastrado = request.form["Username"]
        senha_cadastrada = request.form["Password"]

        if nome_cadastrado not in dados_usuarios or senha_cadastrada != dados_usuarios[nome_cadastrado]:
            mensagem = "Conta não encontrada. Nome de usuário ou senha incorretos!"
        else:
            return redirect(url_for("homepage"))
            # mensagem = f"Conta localizada! Bem-vindo de volta, {nome_cadastrado}!"
    return render_template("login.html", mensagem=mensagem)

@app.route("/", methods=["GET", "POST"])
def cadastro_user():
    mensagem = ""
    if request.method == "POST":
        nome = request.form["Username"]
        senha_user = request.form["Password"]

        if len(nome) > 20:
            mensagem = "Nome inválido! O nome não pode ter mais de 20 caracteres!"
        elif len(senha_user) < 6:
            mensagem = "Senha inválida! A senha precisa ter pelo menos 6 caracteres!"
        elif not verificar_senha_user(senha_user):
            mensagem = "Senha inválida! A senha precisa incluir: número, letra maiúscula e símbolo."
        elif nome in dados_usuarios:
            mensagem = "Esse nome já foi cadastrado!"
        else:
            dados_usuarios[nome] = senha_user
            return redirect(url_for("login_conta_existente"))
    return render_template("cadastro.html", mensagem=mensagem)
    
@app.route("/homepage")
def homepage():
    #  mensagem = ""
    #  mensagem = f"Bem Vindo, !"
    return render_template("homepage.html")

if __name__ == "__main__":
    app.run(debug=True)
