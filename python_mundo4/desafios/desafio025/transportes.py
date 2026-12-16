from abc import ABC, abstractmethod
from rich import print, inspect

class Transporte(ABC):
    def __init__(self, distancia):
        self.distancia = distancia
        self.frete = 0

    @abstractmethod
    def calcular_frete(self, distancia):
        pass


class Moto(Transporte):
    fator = 0.50

    def __init__(self, distancia):
        super().__init__(distancia)

    def calcular_frete(self):
        if self.distancia > 20:
            self.frete = 0
            return f"Distância máxima de 20 Km para ser elegível."
        else:            
            self.frete = self.distancia * Moto.fator
            return f"R${self.frete:.2f}"




class Caminhao(Transporte):
    fator = 1.20

    def __init__(self, distancia):
        super().__init__(distancia)

    def calcular_frete(self):
        if self.distancia < 20:
            self.frete = 0
            return f"Distância mínima de 20 Km para ser elegível."
        else:
            self.frete = self.distancia * Caminhao.fator
            return f"R${self.frete:.2f}"



class Drone(Transporte):
    fator = 9.50

    def __init__(self, distancia):
        super().__init__(distancia)

    def calcular_frete(self):
        if self.distancia > 10:
            self.frete = 0
            return f"Distância máxima de 10 Km para ser elegível."
        else:
            self.frete = self.distancia * Drone.fator
            return f"R${self.frete:.2f}"