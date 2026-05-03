print("=== Calculadora Simples ===")

# Pedindo os números
num1 = float(input("Digite o primeiro número: "))
num2 = float(input("Digite o segundo número: "))

# Escolhendo a operação
operacao = input("Escolha a operação (+, -, *, /): ")

# Fazendo o cálculo
if operacao == "+":
    resultado = num1 + num2
    print(resultado)
elif operacao == "-":
    resultado = num1 - num2
    print(resultado)
elif operacao == "*":
    resultado = num1 * num2
    print(resultado)
elif operacao == "/":
    if num2 != 0:
        resultado = num1 / num2
        print(resultado)
    else:
        resultado = "Erro: divisão por zero"
else:
    resultado = "Operação inválida"

# Mostrando resultado


