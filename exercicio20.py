'''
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

#exercicio 85
print('Exercicio 85 - listas e numeros')
numeros = [[], []]
for i in range(7):
    numero = int(input(f'Digite o {i+1}° número: '))
    if numero % 2 == 0:
        numeros[0].append(numero)
    else:
        numeros[1].append(numero)
numeros[0].sort()
numeros[1].sort()
print(f'Os valores digitados foram : {numeros}')
print(f'Os valores pares foram: {numeros[0]}')
print(f'Os valores impares foram: {numeros[1]}')

#exericio 86
print('Exercicio 86 - listas e matriz')
matriz = [[], [], []]
for indice, elemento  in enumerate(matriz):
    for i in range(3):
        numero = int(input(f'Digite um valor para [{indice}, {i}]: '))
        matriz[indice].append(numero)
print(matriz)
for elemento in matriz:
    print(elemento)
'''

#exericio 87
print('Exercicio 87 - listas e matriz, melhorado')
matriz = [[], [], []]
pares = 0
terceira = 0
maior = 0
for indice, elemento  in enumerate(matriz):
    for i in range(3):
        numero = int(input(f'Digite um valor para [{indice}, {i}]: '))
        matriz[indice].append(numero)
print('*-' * 20)
for elemento in matriz:
    print(elemento)
print('*-' * 20)
for elemento in matriz:
    for i in elemento:
        if i % 2 == 0:
            pares += i
print(f'A soma dos valores pares é {pares}')
for ele in matriz:
    for indice, e in enumerate(ele):
        if indice == 2:
            terceira += e 
print(f'A soma dos valores da terceira coluna é: {terceira}')
for indice, elemento in enumerate(matriz):
    if indice == 1:
        for i in elemento:
            if i > maior:
                maior = i
print(f'O maior valor da segunda linha é {maior}')