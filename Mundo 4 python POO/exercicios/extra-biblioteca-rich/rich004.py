from rich.traceback import install
install()

# melhora a forma de demonstrar erros

def div (x, y):
    return x / y

print(div(50,0))