from rich import print
from rich import inspect
print(int.__dict__)

# inspect do rich cria uma tabela para a melhor visualização excelente para quem está estudando
inspect(int)

# inspect do rich que mostra toda a documentação
inspect(int, all = True)