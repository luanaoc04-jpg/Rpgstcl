#isa escrever aqui o codigo do personagem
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


    # ///////////////////////////////// modificação 1

#     # isa escrever aqui o codigo do personagem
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
#         estado = "de pé" if self.esta_vivo() else "caído"
#         print(f"{self.nome} | {self.classe} | Vida: {self.__vida}/{self.__vida_maxima} | {estado}")

#     def receber_dano(self, dano):
#         if dano < 0:
#             print("Dano inválido!")
#             return
#         self.__vida -= dano
#         if self.__vida < 0:
#             self.__vida = 0

#     def curar(self, pontos):
#         if pontos < 0:
#             print("Cura inválida!")
#             return
#         self.__vida += pontos
#         if self.__vida > self.__vida_maxima:
#             self.__vida = self.__vida_maxima

#     def atacar(self, alvo):
#         if not self.esta_vivo():
#             print(f"{self.nome} está caído e não pode atacar!")
#             return
#         print(f"{self.nome} ataca {alvo.nome} causando {self.__forca} de dano!")
#         alvo.receber_dano(self.__forca)

# isa escrever aqui o codigo do personagem
class Personagem:
    def __init__(self, nome, classe, vida, forca):
        self.nome = nome
        self.classe = classe
        self.__vida = vida
        self.__vida_maxima = vida
        self.__forca = forca

    def get_vida(self):
        return self.__vida

    def get_forca(self):
        return self.__forca

    def esta_vivo(self):
        return self.__vida > 0

    def mostrar(self):
        estado = "vivo :3" if self.esta_vivo() else "morto..."
        print(self.nome, "|", self.classe, "|" "Vida: ", self.__vida, self.__vida_maxima, "|" "Força: ", self.__forca, "|")