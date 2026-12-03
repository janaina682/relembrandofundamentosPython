#exercicio 84
print('Exercicio 84 - lista dentro de lista')
pessoas = list()
pessoa = list()
pesado = list()
leve = list()
qtde = 0
while True:
    pessoa.append(str(input('Digite o nome: ')))
    pessoa.append(float(input('Digite o peso: ')))
    pessoas.append(pessoa[:])
    pessoa.clear()
    qtde += 1
    
    contunuar = str(input('Quer continuar? [S/N] ')).upper()
    if contunuar == 'N':
        break
for p in pessoas:
    if p[1] == 100:
        pesado.append(p[:])
    if p[1] == 70:
        leve.append(p[:])
print(f'Foram registrados {qtde} pessoas')
print(pessoas)
print('O maior peso foi de 100kg. E foi o peso de ',end='')
for p in pesado:
    print(p[0],end=', ')
print()
print('O menor peso foi de 70kg. E foi o peso de ',end='')
for p in leve:
    print(p[0],end=', ')
''''''