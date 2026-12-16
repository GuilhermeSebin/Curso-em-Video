from rich import print
from rich.table import Table

tabela = Table(title="Preços")

tabela.add_column("ID")
tabela.add_column("nome")
tabela.add_column("Preço")

tabela.add_row("1", "Lápis", "R$ 3,00")
tabela.add_row("2", "Borracha", "R$ 5,00")

print(tabela)