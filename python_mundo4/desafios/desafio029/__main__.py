from desafio029 import *
from rich import print, inspect

def main():
    meudiario = Diario()
    meudiario.escrever("É Verdade Esse Bilhete.")
    meudiario.escrever("Pão de batata do Julião")
    meudiario.escrever("Scatman, o melhor cantor do mundo!")
    #inspect(meudiario, methods=True)
    try:
        meudiario.ler("Lamia")
    except Exception as e:
        print(f"[yellow]Erro: {e}[/]")
        



if __name__ == "__main__":
    main()