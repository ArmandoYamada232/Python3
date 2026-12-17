from rich import print
from rich.table import Table

tabela = Table(title="Tabela de preço")

# Da para estilizar como se fosse um css

# Coluna
tabela.add_column("Nome", justify= "right", style = "red")
tabela.add_column("Preço", justify= "right", style = "blue")

# linha
tabela.add_row("Lápis", "R$ 1.50")
tabela.add_row("Sapato", "R$ 45.50")
print(tabela)