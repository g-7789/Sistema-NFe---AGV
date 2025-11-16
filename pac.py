import string

def verificar_senha_user (senha):
  numeros = any(char in string.digits for char in senha)
  letras = any(char in string.ascii_letters for char in senha)
  simbolos = any(char in string.punctuation for char in senha)
  letra_maiscula = any(char in string.ascii_uppercase for char in senha)
  return numeros and letras and simbolos and letra_maiscula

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

  print("\nConta criada com sucesso!\n")
  return True

def area_circulo():
    diametro = int(input ("Informe o diametro: "))
    if cadastro_user():
      # Homepage (falta fazer )
      area = 3.14 * ((diametro/2) * (diametro/2))
      print (f"Area do círculo: {area}")
      return area
    else:
        print("Não")
        return None

# cadastro_user()
area_circulo()





# Importe a biblioteca sqlite3. 
# Use a função connect() passando o nome do arquivo do
# banco de dados, por exemplo, sqlite3.connect('meubanco.db'). 
# Se o arquivo .db não existir, ele será criado automaticamente no
# local onde o script está sendo executado. 