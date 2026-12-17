# Defini os parâmetros como não obrigatórios.

class Usuario:

    """
    Essa classe cria um usuário com nome e idade
    caso não for declarado nenhuma variavel de nome ficara vazio e idade 0
    variavel = Usuario("nome", idade)
    """
    def __init__(self, nome = "", idade = 0):
        self.nome = nome
        self.idade= idade

    def saudacao(self):
        return f"Olá, {self.nome}.sua idade é {self.idade} anos."

    def __str__(self):
        return f"Olá, {self.nome}.sua idade é {self.idade} anos."

    def __getstate__(self):
        return f"Estado: Olá, {self.nome}.sua idade é {self.idade} anos."

A1 = Usuario("Armando", 24)
#(A1.saudacao())

# Mostra a documentação da classe
print(A1.__doc__)
# Mostra a classe como um dicionário
print(A1.__dict__)
# Mostra um dicionario usando metódo get
print(A1.__getstate__())
# por causa do metodo str mostra uma mensagem com o objeto
print(A1)
# Para saber a classe do objeto
print(A1.__class__)