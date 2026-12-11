#luana escrever aqui embaixo o codigo do menu do jogo
def cabecalho():
    print("=====================")
    print("  RPG Só Tem Coca coLa   ")
    print("=====================")

def saudacao(nome):
    print("Olá,", nome)

def criar_personagem(numero):
    print("--- Criando Personagem ---")
    nome = input("Diga o nome: ")
    tipo = input("Tipo (ex: Mago, Guerreiro): ")
    vida = int(input("Quanto de vida?: "))
    
    return nome, tipo, vida

def ficha(nome, tipo, vida):
    print(nome, "—", tipo, "—", vida)


cabecalho()

saudacao("Luana")
saudacao("Luiz Carlos")
saudacao("Isabella")

personagens = []
for i in range(1, 4):
    nome_p, tipo_p, vida_p = criar_personagem(i)
    personagens.append((nome_p, tipo_p, vida_p))

print("=====================")
print("  FICHAS CADASTRADAS ")
print("=====================")

for p in personagens:
    ficha(p[0], p[1], p[2])