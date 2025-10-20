# Solicita ao usuário o número para calcular o fatorial
numero = int(input("Digite um número para calcular o fatorial: "))

# Inicializa o fatorial com 1
fatorial = 1

# Calcula o fatorial usando loop
for i in range(1, numero + 1):
    fatorial *= i

print(f"O fatorial de {numero} é {fatorial}")
