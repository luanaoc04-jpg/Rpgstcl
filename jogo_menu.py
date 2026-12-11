# luana escrever aqui embaixo o codigo do menu do jogo
from personagem import Personagem
from guilda import Guilda

def cabecalho():
    print("==========================")
    print("   RPG Só Tem Coca coLa   ")
    print("==========================")

def saudacao(nome):
    print(f"Olá, {nome}! Bem-vindo(a) ao jogo.\n")

def ficha(personagem):
    print(f"{personagem.nome} — {personagem.classe} — Vida: {personagem.get_vida()} — Força: {personagem.get_forca()}")

# --- Execução Principal do Jogo ---
if __name__ == "__main__":
    cabecalho()
    saudacao("Jogador")

    # Personagens predefinidos
    otto = Personagem("Otto", "Vampiro", 90, 25)
    pucall = Personagem("Pucall", "Deus", 500, 80)
    nitta = Personagem("Nitta", "Mago", 50, 40)

    # Criando a guilda com todos eles
    minha_guilda = Guilda("Os GUri")
    minha_guilda.adicionar_membro(otto)
    minha_guilda.adicionar_membro(pucall)
    minha_guilda.adicionar_membro(nitta)

    # Menu de escolha
    print("Escolha o seu personagem:")
    print("1 - ", end="")
    ficha(otto)
    print("2 - ", end="")
    ficha(pucall)
    print("3 - ", end="")
    ficha(nitta)

    opcao = input("Digite o personagem que você quer escolher (1, 2 ou 3): ")

    if opcao == "1":
        escolhido = otto
    elif opcao == "2":
        escolhido = pucall
    elif opcao == "3":
        escolhido = nitta
    else:
        print("Opção inválida! Selecionando Pucall ja q ele é um Deus nekkkk.")
        escolhido = pucall

    print("--- Personagem Escolhido ---")
    escolhido.mostrar()

    # Mostrando todos os integrantes da guilda
    minha_guilda.listar_membros()