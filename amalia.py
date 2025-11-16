import string

dados_usuarios = {}

def verificar_senha_user (senha):
  numeros = any(char in string.digits for char in senha)
  letras = any(char in string.ascii_letters for char in senha)
  simbolos = any(char in string.punctuation for char in senha)
  letra_maiscula = any(char in string.ascii_uppercase for char in senha)
  return numeros and letras and simbolos and letra_maiscula

def senha_incorreta (nome):
    escolha = input ("Oops, parece que está tendo problemas com seu cadastro.\nDeseja trocar sua senha?")
    if escolha == "s":
        nova_senha = input("Digite a nova senha: ")
        if verificar_senha_user(nova_senha):
          dados_usuarios[nome] = nova_senha
          print("Senha alterada com sucesso!\n")

def cadastro_user():
  nome = input("Nome: ")
  if len (nome) > 20:
    print("\nNome inválido! O nome não pode ter mais de 20 caracteres!")
    return False
  senha_user = input("Senha: ")
  if len (senha_user) < 6:
    print("\nSenha inválida! A senha precisa ter mais de 6 caracteres!")
    return False
  if not verificar_senha_user(senha_user):
    print("\nSenha inválida! A senha precisa incluir:\n\n\tMais de 6 caracteres\n\tNúmero\n\tLetra maíuscula\n\tCaracteres especiais")
    return False

  dados_usuarios[nome] = senha_user
  print("\nConta criada com sucesso!\n")
  return True

def login_conta_existente ():
    print("\n\tLOGIN\n")
    
    nome_cadastrado = input("Nome: ")
    if nome_cadastrado not in dados_usuarios:
        return
    
    tentativa_senha = 0
    while tentativa_senha < 3:
      senha_cadastrada = input("Senha: ")
      if senha_cadastrada == dados_usuarios[nome_cadastrado]:
        print (f"\nConta localizada! Bem vindo de volta, {nome_cadastrado}")
        return
      else:
        tentativa_senha += 1    
        print (f"Senha incorreta! Tentativas restantes: {3-tentativa_senha}")
    
    senha_incorreta (nome_cadastrado)
    
cadastro_user()
login_conta_existente()