class Conversor:

    @staticmethod
    def converter():
        num_converter = int(input('Insira um número para converter: '))
        print(f"Agora escolha número de 1 a 3 para selecionar a opção que quer converter o número {num_converter}")
        print("1 - Binário")
        print("2 - octal")
        print("3 - hexadecimal")
        num_escolhido = int(input('Insira um número para escolher a conversão: '))

        match num_escolhido:
            case 1:
                print(f"O número: {num_converter} em binário é: {bin(num_converter)}")
            case 2:
                print(f"O número: {num_converter} em Octal é: {oct(num_converter)}")
            case 3:
                print(f"O número: {num_converter} em Hexadecimal é: {hex(num_converter)}")


n = Conversor()
n.converter()