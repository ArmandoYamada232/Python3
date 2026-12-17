from rich import print

# Essa empresa é um atributo de classe

class Funcionario:
    empresa = "Curso em video"

    def __init__(self, nome, setor, cargo):
        self.nome = nome
        self.setor = setor
        self.cargo = cargo

    def apresentacao(self):
        return f"Olá, [red]{self.nome}[/], seu cargo é: [blue]{self.cargo}[/] | trabalhando no setor de: [green]{self.setor}[/] na empresa {Funcionario.empresa}"


f1 = Funcionario("Armando", "TI", "Engenheiro de software")
print(f1.apresentacao())