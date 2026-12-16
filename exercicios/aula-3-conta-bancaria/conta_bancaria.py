class ContaBancaria:
    """
    Classe cria uma conta bancária que permite fazer depósitos e saques.
    """
    def __init__(self,titular, id, saldo = 0):
        self.titular = titular
        self.id = id
        self.saldo = saldo

    def depositar(self,deposito):
        self.saldo += deposito
        print(f"Depósito de R${deposito:.2f} autorizado com sucesso na conta: {self.id}.")

    def sacar(self, saque = 0):
        if saque <= self.saldo:
            self.saldo -= saque
            print(f"Saque de R${saque:.2f} autorizado com sucesso na conta: {self.id}.")
        else:
            print("Valor insuficiente")

    def mostrar_conta(self):
        return (f"Titular: {self.titular} |"
                f"id: {self.id} |"
                f"saldo da conta: {self.saldo:.2f} |")

    def __str__(self):
        return (f"Titular: {self.titular} |"
                f"id: {self.id} |"
                f"saldo da conta: {self.saldo:.2f} |")

c1 = ContaBancaria("Maurinho", 121, 3000)
print(c1.__doc__)
c1.depositar(200)
print(c1)
c1.sacar(100000)
print(c1.mostrar_conta())

