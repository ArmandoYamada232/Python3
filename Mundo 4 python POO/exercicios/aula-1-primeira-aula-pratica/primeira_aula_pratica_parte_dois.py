class Aluno:
    def __init__(self,nome, idade):
        self.nome = nome
        self.idade = idade

    def saudacao(self):
        return f'Olá,{self.nome}. Bem vindo!!'

    def aniversario(self):
        self.idade += 1
        return self.idade

aluno1 = Aluno('Armando', 24)
print(aluno1.saudacao())
print(aluno1.aniversario())