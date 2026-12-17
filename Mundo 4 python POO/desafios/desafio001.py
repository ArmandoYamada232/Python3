from rich import print
from rich.panel import Panel

# Expand serve para deixar o panel do tamanho do conteúdo

class Produto:
    def __init__(self, nome, preco):
        self.nome = nome
        self.preco = preco


    def etiqueta(self):
        etiquet = Panel(f"[yellow]nome:[/] [green]{self.nome}\n[/]{15*"[blue]-[/]"}\n[yellow]preço:[/] [red]{self.preco}[/]", title = "Etiqueta", expand = False)
        return etiquet

p1 = Produto("lápis", "2.50")
print(p1.etiqueta())