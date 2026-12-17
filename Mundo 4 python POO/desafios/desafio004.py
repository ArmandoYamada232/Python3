from rich.panel import Panel
from rich.console import Console
console = Console()

class Gamer:
    def __init__(self, nome:str, nick:str):
        self.nome = nome
        self.nick = nick
        self.lista_fav = []

    def add_fav(self, jogo):
        self.lista_fav.append(jogo)
        return self.lista_fav

    def ficha_gamer(self):
        ficha = Panel(f"Nome real: {self.nome}\n"
                f"Jogos favoritos:\n{"\n".join(self.lista_fav)}", title = self.nick)
        return ficha

g1 = Gamer("Armando", "< Robodoy >")
g1.add_fav("Red Dead 2")
g1.add_fav("Dragon Ball budokai Tenkaichi 3")
console.print(g1.ficha_gamer())
