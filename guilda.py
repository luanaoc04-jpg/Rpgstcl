# Luiz escreve aq
from personagem import Personagem

class Guilda:
    def __init__(self, nome):
        self.nome = nome
        self.membros = []

    def adicionar_membro(self, personagem):
        if isinstance(personagem, Personagem):
            self.membros.append(personagem)
        else:
            print("Erro: só Personagem podem entrar na guilda.")

    def listar_membros(self):
        print("Os Guri da Guilda: ", self.nome)
        for membro in self.membros:
            membro.mostrar()
        print("--------------------------------------")