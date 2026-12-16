from abc import ABC, abstractmethod


class BebidaQuente(ABC):
    def preparar(self):
        print("---- Iniciando preparo ----")
        self.ferver_agua()
        self.misturar()
        self.servir()
        print("---- Bebida pronta ----\n")
    
    def ferver_agua(self):
        print("1. Fervendo água...")
        
    
    @abstractmethod
    def misturar(self):
        pass
    
    @abstractmethod
    def servir(self):
        pass
    
    
class Cafe(BebidaQuente):
    def misturar(self):
        print("2. Passando água pelo pó de café.")
    
    def servir(self):
        print("3. Servindo em copo americano.")



class Cha(BebidaQuente):
   def misturar(self):
        print("2. Colocando o sachê de chá na xícara.")
    
   def servir(self):
        print("3. Servindo na caneca de chá.")



class Leite(BebidaQuente):
    def misturar(self):
        print("2. Aplicação de vapor no leite.")
    
    def servir(self):
        print("3. Servindo em xícara grande.")