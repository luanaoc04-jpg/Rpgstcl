# class Personagem:
#     def __init__(self, nome, classe, vida, forca):
#         self.nome = nome
#         self.classe = classe
#         self.__vida = vida
#         self.__vida_maxima = vida
#         self.__forca = forca

#     def get_vida(self):
#         return self.__vida

#     def esta_vivo(self):
#         return self.__vida > 0

#     def mostrar(self):
#         if self.esta_vivo():
#             estado = "de pé"
#         else:
#             estado = "caído"
#         print(self.nome, "|", self.classe, "| vida:", self.__vida, "|", estado)

#     def receber_dano(self, dano):
#         if dano < 0:
#             print("Dano inválido!")
#             return
#         self.__vida = self.__vida - dano
#         if self.__vida < 0:
#             self.__vida = 0

#     def curar(self, pontos):
#         if pontos < 0:
#             print("Cura inválida!")
#             return
#         self.__vida = self.__vida + pontos
#         if self.__vida > self.__vida_maxima:
#             self.__vida = self.__vida_maxima

#     def atacar(self, alvo):
#         print(self.nome, "ataca", alvo.nome, "causando", self.__forca, "de dano")
#         alvo.receber_dano(self.__forca)

# print("Classe criada.")

# ///////////////////////////////////// 111111 modificação

# from personagem import Personagem

# class Guilda:
#     def __init__(self, nome):
#         self.nome = nome
#         self.membros = []

#     def adicionar_membro(self, personagem):
#         if isinstance(personagem, Personagem):
#             self.membros.append(personagem)
#             print(f"{personagem.nome} entrou para a guilda {self.nome}!")
#         else:
#             print("Erro: apenas objetos do tipo Personagem podem entrar na guilda.")

#     def listar_membros(self):
#         print(f"\n--- Membros da Guilda: {self.nome} ---")
#         for membro in self.membros:
#             membro.mostrar()
#         print("--------------------------------------\n")

# //////////////////////// 2 modfiiv azida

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