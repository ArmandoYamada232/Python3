class MinhaClasse:
    def __init__(self,nome, idade):
        self.nome = nome
        self.idade = idade


    def ola_para_vc(self):
        print(f'Olá {self.nome} sua idade é {self.idade} anos')

    def aniversario(self):
        self.idade += 1
        return f'Você fez aniversário {self.nome} sua idade agora é {self.idade}'



# Instanciação do objeto
obj = MinhaClasse('armando', 24)

# chamada do metodo
# Não precisa utilizar o print pq eu utilizei o print
obj.ola_para_vc()

# precisa utilizar o print pq eu utilizei o return
print(obj.aniversario())

