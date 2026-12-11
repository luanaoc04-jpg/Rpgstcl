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