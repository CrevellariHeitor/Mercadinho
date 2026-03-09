
compras = {}

while True:
    produtos = input('Digite o produto que deseja: ').strip()
    
    while True:
        try:
            valor = float(input('Digite o valor do produto: '))
            break
        except ValueError:
            print('ERRO: Por favor, digite apenas números.')

    compras[produtos] = valor

    resposta = str(input('Deseja comprar mais? (S/N) ')).strip().lower()

    while resposta not in ['s', 'n']:
        print('Digite apenas "S" ou "N"')
        resposta = str(input('Deseja comprar mais? (S/N) '))

    if resposta.lower() == 'n':
        break

    print('\nCarrinho atual:', compras)

print('Itens comprados:')
for item, preco in compras.items():
    print(f'{item}: R$ {preco:.2f}')

total = sum(compras.values())

print('\nValor total:', total)


 