n1=int(input("Digite um numero inteiro com casa decimal: "))
n2=int(input("Digite outro numero inteiro com casa decimal: "))
operacao=input("Informe qual operação matematica quer: ")
if operacao == "+":
    print("O resultado da sua operação é",n1+n2)
elif operacao == "-":
    print("O resultado da sua operação é",n1-n2)
elif operacao == "/":
    print("O resultado da sua operação é",n1/n2)
elif operacao == "*":
    print("O resultado da sua operação é",n1*n2)
elif operacao == "**":
    print("O resultado da sua operação é",n1**n2)
elif operacao == "%":
    print("O resultado da sua operação é",n1%n2)
