from rich import print
from time import sleep


class Livro:
    def __init__(self, titulo, paginas):
        self.titulo = titulo
        self.total_paginas = paginas
        self.pagina_atual = 1

        print(
            f"Livro: [blue]{self.titulo}[/] tem [red]{self.total_paginas}[/] páginas e você está na página [green]{self.pagina_atual}[/]."
        )

    def avancar_paginas(self, qtd=1):
        for _ in range(qtd):
            if not self.fim_do_livro():
                self.pagina_atual += 1
                print(f"Pág {self.pagina_atual} -> ", end='')
                sleep(0.2)

        print(f"[blue]Você está na página [yellow]{self.pagina_atual}[/yellow][/blue]")
        if self.fim_do_livro():
            print(f"Fim do livro: {self.titulo}.")

    def fim_do_livro(self) -> bool:
        return self.pagina_atual >= self.total_paginas


l1 = Livro("Charlie Bukowski: Notas de um Velho Safado", 350)
l2 = Livro("Jurassic Park", 500)

l1.avancar_paginas(1)
l2.avancar_paginas(50)