#isa escrever aqui o codigo do personagem

class personagem:
    def __init__(self, nome, vida, forca):
        self.nome = nome
        self._vida = vida
        self._forca = forca
    
    def get_vida (self):
        return self.__vida
    def estar_vivo(self):
    
    def receber_dano(self, dano):
       
    
    def curar(self, pontos):
    
    def atacar(self, alvo):
        print(self.nome, "ataca", alvo.nome)
        alvo.receber_dano(self._forca)
    
    def __str__(self):