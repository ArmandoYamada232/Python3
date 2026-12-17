class Emprestimo:
    def __init__(self, valor_da_casa: float, salario:float, qtd_anos_pagando: int):
        self.valor_da_casa = valor_da_casa
        self.salario = salario
        self.qtd_anos_pagando = qtd_anos_pagando

    def calcular_valor_da_prestacao(self):
        meses_pagando = self.qtd_anos_pagando * 12
        prestacao = self.valor_da_casa / meses_pagando
        limite_de_trinta = (self.salario * 30)/100

        if prestacao <= limite_de_trinta:
            return f"Aprovado! você terá que pagar R${prestacao:.2f} por {self.qtd_anos_pagando} anos que são equivalentes a {meses_pagando} meses "
        else:
            return "reprovado"

emprestimo1 = Emprestimo(200000, 3000, 20)
print(emprestimo1.calcular_valor_da_prestacao())
