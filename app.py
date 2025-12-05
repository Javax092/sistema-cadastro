import json
import os

ARQUIVO = "usuarios.json"

# --------------------------
# Funções de persistência
# --------------------------

def carregar_usuarios():
    if not os.path.exists(ARQUIVO):   #se o arquivo nao existir, retorna lista vazia
        return []
    with open(ARQUIVO, "r") as f:
        return json.load(f)  #carrega e retorna a lista dos usuarios

def salvar_usuarios(usuarios):
    with open(ARQUIVO, "w") as f:
        json.dump(usuarios, f, indent=4) #salva a lista de usuarios no arquivo com indentação

# --------------------------
# Funções do sistema
# --------------------------

def cadastrar_usuario(usuarios):
    nome = input("Nome: ").strip()
    email = input("Email: ").strip()
    senha = input("Senha: ").strip()

    # Validação simples
    if any(u["email"] == email for u in usuarios):
        print("❌ Email já cadastrado!")
        return

    usuarios.append({
        "nome": nome,
        "email": email,
        "senha": senha
    })

    salvar_usuarios(usuarios)
    print("✅ Usuário cadastrado com sucesso!")

def listar_usuarios(usuarios):
    if not usuarios:
        print("Nenhum usuário cadastrado.")
        return

    print("\n--- LISTA DE USUÁRIOS ---")
    for u in usuarios:
        print(f"Nome: {u['nome']} | Email: {u['email']}")
    print("--------------------------\n")

def buscar_usuario(usuarios):
    email = input("Digite o email para busca: ").strip()
    for u in usuarios:
        if u["email"] == email:
            print("Usuário encontrado!")
            print(f"Nome: {u['nome']}")
            print(f"Email: {u['email']}")
            return
    print("❌ Usuário não encontrado.")

# --------------------------
# Menu principal
# --------------------------

def menu():
    usuarios = carregar_usuarios()

    while True:
        print("\n====== SISTEMA DE CADASTRO ======")
        print("1 - Cadastrar usuário")
        print("2 - Listar usuários")
        print("3 - Buscar usuário")
        print("4 - Sair")
        escolha = input("Escolha: ")

        if escolha == "1":
            cadastrar_usuario(usuarios)
        elif escolha == "2":
            listar_usuarios(usuarios)
        elif escolha == "3":
            buscar_usuario(usuarios)
        elif escolha == "4":
            print("Saindo...")
            break
        else:
            print("Opção inválida. Tente novamente.")

# Executa o sistema
menu()
  

print("Sistema atualizado")
