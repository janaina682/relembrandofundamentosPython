#exercicio 88
print('Exercicio 88 - jogo da mega')
from time import sleep
import random
qtde_jogos = int(input('Quantos jogos você quer que eu sorteie? '))
jogos = list()
for i in range(qtde_jogos):
    jogo = list()
    for i in range(6):
        while True:
            numero = random.randint(1,60)
            if numero not in jogo:
                jogo.append(numero)
                break
    jogos.append(jogo[:])
sleep(1)
print(f'-----SORTEANDO {qtde_jogos} JOGOS-----')
for indice, jogo in enumerate(jogos):
    print(f'Jogo {indice + 1}: {jogo}')
    sleep(1)
print('----- BOA SORTE -----')