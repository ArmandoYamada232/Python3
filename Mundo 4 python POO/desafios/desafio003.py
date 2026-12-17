class Livro:
    def __init__(self, titulo_livro: str,qtd_paginas_total: int):
        self.titulo_livro = titulo_livro
        self.qtd_paginas_total = qtd_paginas_total
        self.pagina_atual = 1

    def abrir_livro(self):
        print(f"Você acabou de abrir o livro {self.titulo_livro} que tem um total de {self.qtd_paginas_total} e você está na página {self.pagina_atual}")

    def avancar_pagina(self, qtd_pagina = 1):
        pass


l1 = Livro("Oiiigo", 100)
l1.abrir_livro()