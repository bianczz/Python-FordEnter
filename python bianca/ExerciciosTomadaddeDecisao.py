n1=float(input("Digite um numero, "))
n2=float(input("Digite novamente um novo numero, "))
if n1>n2:
    print("O numero",n1, "é maior que",n2)
else:
    print("O numero",n1, "é menor que",n2)

ec=input("Qual seu estado civil? digite apenas a primeira letra ou (O) para Outros: ")
if ec == "C":
    print("Você é casado")
elif ec == "S":
    print("Você é solteiro")
elif ec == "D":
    print("Você é divorciado")
elif ec == "V":
    print("Você é viuvo")
elif ec == "O":
    print("Outros")


