quantidade = int(input("Quantos números usará na sua operação? "))
numeros = []
for i in range(quantidade):
    valor = int(input("Digite um valor: "))
    numeros.append(valor)
operação = input("Qual operação deseja realizar?(+, -, *, /): ")
resultado = numeros[0]
for n in numeros[1:]:
    if operação == '+':
        resultado = resultado + n # Se for -
    elif operação == '-':
        resultado = resultado - n #Se for *
    elif operação == '/':
        resultado = resultado / n #Se for /
    elif operação == '*':
        resultado = resultado * n
print(resultado)