from rich import print
from rich.panel import Panel

# Caixa é um objeto de Panel e para mostrar a caixa precisa: print(caixa)

caixa = Panel("TESTE", title="Caixa",style = "red")
print(caixa)