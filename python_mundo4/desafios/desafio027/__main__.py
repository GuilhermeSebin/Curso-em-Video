from personagem_rpg import *
from rich import print, inspect
from rich.panel import Panel


def main():
    p1 = Guerreiro("Tony Hawk", 1500)
    p2 = Mago("Patolino", 1300)
    
    p1.atacar(p2, 300)
    p2.atacar(p1, 500)
    p1.curar()
    p2.curar()
    #inspect(p1, methods=True)
    
    
    


if __name__ == "__main__":
    main()
    
    