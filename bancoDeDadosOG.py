import sqlite3
import string

# Função para validar senha
def verificar_senha(password):
    numero = any(char in string.digits for char in password)
    letra = any(char in string.ascii_letters for char in password)
    simbolo = any(char in string.punctuation for char in password)
    letraMaiuscula = any(char in string.ascii_uppercase for char in password)

    return numero and letra and letraMaiuscula and simbolo



# Função para cadastrar dados do usuário
def cadastro_user():
    username = input("Nome: ")

    if len(username) > 20:
        print("\nNome inválido! O nome não pode ter mais que 20 caracteres")
        return None, None  # ERRO → retorna valores vazios

    password_user = input("Senha: ")

    if len(password_user) < 6:
        print("\nSenha inválida! A senha precisa ter mais de 6 caracteres")
        return None, None

    if not verificar_senha(password_user):
        print("Senha inválida! A senha deve conter número, letra, letra maiúscula e símbolo.")
        return None, None

    return username, password_user


# 1. Conectar ou criar o banco
conn = sqlite3.connect("Dados_Users.db")
cursor = conn.cursor()

# 2. Criar tabela (se não existir)
cursor.execute("""
CREATE TABLE IF NOT EXISTS Dados_Users (
    username TEXT UNIQUE NOT NULL PRIMARY KEY,
    password TEXT NOT NULL
)
""")

print("Banco e tabela carregados.\n")

# 3. Função para adicionar usuário
def add_user():
    username, password = cadastro_user()

    # Se os dados forem inválidos, a função retorna None
    if username is None or password is None:
        return

    try:
        cursor.execute(
            "INSERT INTO Dados_Users (username, password) VALUES (?, ?)",
            (username, password)
        )
        conn.commit()
        print(f"\nUsuário '{username}' inserido com sucesso!")

    except sqlite3.IntegrityError:
        print("⚠️  Usuário já existe no banco.")


# Chamar função para cadastrar
add_user()

# 4. Listar usuários cadastrados
cursor.execute("SELECT * FROM Dados_Users")
users = cursor.fetchall()

print("\nUsuários no banco:")
for u in users:
    print(u)

# Fechar conexão
conn.close()
