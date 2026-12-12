from typing import Counter
print('mesa rpg TESTE')

Counter = 1
def jogo():
  nome_jogo = input('Digite o nome do Jogo: ')
  return nome_jogo

def mestre():
  nome_mestre = input('Digite o nome do Mestre')
  return nome_mestre

def jogador():
  nome_jogador = input('Digite o nome do Jogador: ')
  return nome_jogador

def mais_jogador():
  while True:
    mais_jogador1 = input('Adcionar mais Jogador? (0 yes or 1 no): ').strip()

    if  mais_jogador1 == '0':
      jogadores = input('Digite o nome do Jogador:')
      gamer = [].append(jogadores)
      print(jogadores)

    elif mais_jogador1 == '1':
      break
    else:
      print('Digite uma opção válida')
      continue
  return jogadores

def main():
    print(jogo())
    mestre()
    jogador()
    mais_jogador()


if __name__ == '__main__':
  main()



