from poligono import *
from rich import print, inspect

def main():
    q = Quadrado(20)
    print(f"Um quadrado de lado {q.lado} cm possui perímetro de {q.perimetro():.2f}cm.")
    print(f"Um quadrado de lado {q.lado} cm possui área de {q.area():.2f} cm2.")
    
    
    c = Circulo(5)
    print(f"O círculo de raio {c.raio}cm possui perímetro de {c.perimetro():.2f}cm.")    
    print(f"O círculo de raio {c.raio}cm possui área de {c.area():.2f} cm2.")
    
    
    
if __name__ == "__main__":
    main()