def calculadora():
    print("Selecione a operação:")
    print("1 - Soma")
    print("2 - Subtração")
    print("3 - Multiplicação")
    print("4 - Divisão")

    while True:
        escolha = input("Digite a opção (1/2/3/4): ")

        if escolha in ['1', '2', '3', '4']:
            try:
                num1 = float(input("Digite o primeiro número: "))
                num2 = float(input("Digite o segundo número: "))
            except ValueError:
                print("Entrada inválida. Por favor, digite números válidos.")
                continue

            if escolha == '1':
                resultado = num1 + num2
                print(f"{num1} + {num2} = {resultado}")

            elif escolha == '2':
                resultado = num1 - num2
                print(f"{num1} - {num2} = {resultado}")

            elif escolha == '3':
                resultado = num1 * num2
                print(f"{num1} * {num2} = {resultado}")

            elif escolha == '4':
                if num2 == 0:
                    print("Erro! Divisão por zero não é permitida.")
                else:
                    resultado = num1 / num2
                    print(f"{num1} / {num2} = {resultado}")

        else:
            print("Opção inválida. Tente novamente.")

        # Pergunta se o usuário deseja continuar
        continuar = input("Deseja fazer outro cálculo? (s/n): ")
        if continuar.lower() != 's':
            print("Obrigado por usar a calculadora!")
            break

if __name__ == "__main__":
  calculadora()