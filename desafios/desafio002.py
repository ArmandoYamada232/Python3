from rich.panel import Panel
from rich.console import Console
console = Console()

class Churrasco:
    def __init__(self, titulo: str, qtd_pessoas: int):
        self.titulo = titulo
        self.qtd_pessoas = qtd_pessoas


    def analisar(self):
        qtd_carne = self.qtd_pessoas * 400
        custo_total = 82.40 * (qtd_carne /1000)
        custo_por_pessoa = custo_total / self.qtd_pessoas
        panela = Panel(f"Analisando o {self.titulo} com {self.qtd_pessoas} convidados.\n"
                       f"Cada participante comerá 400g de carne e cada Kg custa R$ 82.40\n"
                       f"Recomenda-se comprar {qtd_carne /1000}kg de carne\n"
                       f"O custo total será de R${custo_total:.2f}\nCada pessoa pagará R${custo_por_pessoa:.2f} para participar", title = self.titulo, expand = False)
        return panela



churras1 = Churrasco("Churrasco dos irmãos Casassi", 15)
console.print(churras1.analisar())