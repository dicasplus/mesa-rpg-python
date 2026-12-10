print("MESA RPG\n")


def mestre(nome):
    mestre = input(f"Digite o nome do mestre jogo {nome}: ")
    print(f"O mestre do jogo é: {mestre}")
    return mestre

''' def jogador(nome):
    jogador = input(f"Digite o nome do jogador do jogo {nome}: ")
    print(f"O jogador do jogo é: {jogador}")
    return jogador
'''
def main():
    nome = input("Digite o nome do jogo: ")
    mestre(nome)
    jogador(nome)
    
def lista_jogadores():
    jogadores = []
    while True:
        jogador = input("Digite o nome do jogador (ou 'sair'.upper() para encerrar): ")
        if jogador.lower() == 'sair':
            break
        jogadores.append(jogador)
    print("Lista de jogadores:", jogadores)
    return jogadores

def main():
    nome = input("Digite o nome do jogo: ")
    print(f"O nome do jogo é: {nome}")
    mestre(nome)
    lista_jogadores()
    print('Seja bem-vindos(as) ao jogo!')
    return mestre,lista_jogadores


if __name__ == "__main__":
    main()
    


