#luana escrever aqui embaixo o codigo do menu do jogo

# def cabecalho():
#     print("=====================")
#     print("  RPG Só Tem Coca coLa   ")
#     print("=====================")

# def saudacao(nome):
#     print("Olá,", nome)

# def ficha(nome, tipo, vida):
#     print(nome, "—", tipo, "— Vida:", vida)

# ficha("Otto", "Vampiro", 90)
# ficha("Pucall", "Deus", 500)
# ficha("Nitta", "Mago", 50)


# modificação 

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
    # Adaptado para receber um objeto Personagem diretamente
    print(f"{personagem.nome} — {personagem.classe} — Vida: {personagem.get_vida()}")

# --- Execução Principal do Jogo ---
if __name__ == "__main__":
    cabecalho()
    jogador = input("Digite seu nome de jogador: ")
    saudacao(jogador)

    # Criando os personagens reais usando a classe Personagem (com força adicionada)
    otto = Personagem("Otto", "Vampiro", 90, 25)
    pucall = Personagem("Pucall", "Deus", 500, 80)
    nitta = Personagem("Nitta", "Mago", 50, 40)

    # Exibindo as fichas iniciais usando a função da Luana
    print("Personagens disponíveis:")
    ficha(otto)
    ficha(pucall)
    ficha(nitta)
    print()

    # Criando a guilda e adicionando os personagens
    minha_guilda = Guilda("Os Guardiões da Coca")
    minha_guilda.adicionar_membro(otto)
    minha_guilda.adicionar_membro(pucall)
    minha_guilda.adicionar_membro(nitta)

    # Mostrando o status completo da guilda
    minha_guilda.listar_membros()

    # Testando a interação de combate e cura
    nitta.atacar(otto)
    otto.mostrar()
    otto.curar(15)
    otto.mostrar()