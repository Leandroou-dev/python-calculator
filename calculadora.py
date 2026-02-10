while True:
    # input dol usuario
    numero_1 = input('digite um numero: ')
    numero_2 = input('digite outro numero: ')
    operador = input('digite um operador (+,-,*,/): ')
    # validação do input
    numeros_validos = None
    
    try:
        num1_float = float(numero_1)
        num2_float = float(numero_2)
        numeros_validos = True
    except:
        numeros_validos = None
    
    if numeros_validos is None:
        print('algum dos numeros esta invalido')
        continue

    operador_valido = '+*/-'
    if len(operador) > 1:
        print('digite apenas um operador!')
        continue
    
    if operador not in operador_valido:
        print('digite um operador valido')
        continue
# operações
    if operador == '-':
        print(f'O resultado da conta de {num1_float} - {num2_float} é: {num1_float - num2_float}')
    elif operador == '+':
        print(f'O resultado da conta de {num1_float} + {num2_float} é: {num1_float + num2_float}')
    elif operador == '*':
        print(f'O resultado da conta de {num1_float} * {num2_float} é: {num1_float * num2_float}')
    elif operador == '/':
        try:
            print(f'O resultado da conta de {num1_float} / {num2_float} é: {num1_float / num2_float}')
        except:
            print('não existe divisão por 0')
            continue
    sair = input('Voce deseja sair? [s]im: ').lower().startswith('s')
    if sair is True:
        print('voce saiu')
        break
    
    