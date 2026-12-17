# Esse in na condição elif é (esta em)
nome = str(input("Nome:"))
if nome == "Armando":
    print("Olá, Que nome bonito. Tenha um bom dia.")
elif nome == "Casassi" or "Maureco":
    print("Que nome feio")
elif nome in "Itallo Joaquim Lima":
    print("Você com certeza é amigo do pedro jump")
else:
    print(f"Olá {nome}, tenha um bom dia.")