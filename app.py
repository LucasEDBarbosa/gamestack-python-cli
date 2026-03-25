import json
import os

ARQUIVO_JSON = 'meus_jogos.json'

def carregar_jogos():
    """Lê o arquivo JSON e retorna uma lista de jogos."""
    if not os.path.exists(ARQUIVO_JSON):
        return []
    with open(ARQUIVO_JSON, 'r', encoding='utf-8') as f:
        try:
            return json.load(f)
        except json.JSONDecodeError:
            return []
        
def salvar_jogos(lista_jogos):
    """Salva a lista atualizada no arquivo JSON."""
    with open(ARQUIVO_JSON, 'w', encoding='utf-8') as f:
        json.dump(lista_jogos, f, indent=4, ensure_ascii=False)

def adicionar_jogo(lista):
    nome = input("\n🎮 Nome do Jogo: ")
    plataforma = input("🖥️ Plataforma(PC, PS5, etc): ")
    status = input("📄 Status (Backlog, Jogando, Zerado): ")

    novo_jogo = {
        "nome": nome,
        "plataforma": plataforma,
        "status": status
    }        

    lista.append(novo_jogo)
    salvar_jogos(lista)
    print(f"\n✅ {nome} adicionado com sucesso!")

def listar_jogos(lista):
    print("\n--- MINHA COLEÇÃO DE GAMES---")
    if not lista:
        print("Sua lista está vazia. Que tal adicionar um jogo?")
    else:
        for i, jogo in enumerate(lista,1):
            print(f"{i}. {jogo['nome']} [{jogo['plataforma']}] - Status: {jogo['status']}")
            print("-" * 30)

def remover_jogo(lista):
    listar_jogos(lista)
    if not lista:
        return

    try:
        indice = int(input("\nDigite o número do jogo que deseja remover: ")) - 1
        removido = lista.pop(indice)
        salvar_jogos(lista)
        print(f"\n❌ {removido['nome']} foi removido da sua coleção.")
    except (ValueError, IndexError):
        print("\n⚠️ Número invalido! Tente novamente.")

def menu():
    jogos = carregar_jogos()

    while True:
        print("\n" + "="*20)
        print("🎮 GAMESTACK CLI")
        print("="*20)
        print("1. Adicionar Jogo")
        print("2. Listar minha Coleção")
        print("3. Remover jogo da Coleção")
        print("4. Sair")

        opcao = input("\nEscolha uma opção: ")

        if opcao == '1':
            adicionar_jogo(jogos)
        elif opcao == '2':
            listar_jogos(jogos)
        elif opcao == '3':
            remover_jogo(jogos)    
        elif opcao == '4':
            print("Saindo... Até a próxima!")
            break
        else:
            print("Opção inválida!")

if __name__ == "__main__":
    menu()                                