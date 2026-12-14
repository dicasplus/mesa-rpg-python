def nome_jogo():

    while True:
        jogo = input("Nome do seu Jogo: ").strip()

        if jogo == "":
            print("NOME INVÁLIDO")
            continue

        return jogo


def nome_mestre():
    while True:
        mestre = input("Nome do mestre do Jogo: ").strip()

        if mestre == "":
            print("NOME INVÁLIDO")
            continue
        return mestre


def nome_jogadores():
    lista_jogador = []
    print("Aperte a Tecla 0 para cancelar os cadastros.")
    while True:
        nome = input("Digite o nome: ").strip()

        if nome == "":
            print("NOME INVALIDO")
            continue
        elif nome == "0":
            print("Cadastro encerrado")
            break

        lista_jogador.append(nome)
    return lista_jogador


def main():
    nome_do_jogo = nome_jogo()
    mestre_jogo = nome_mestre()
    jogadores = nome_jogadores()

    print(f"Mesa RPG\n Nome do Jogo: {nome_do_jogo}\n")
    print(f"Mestre\n Nome do Mestre: {mestre_jogo}\n")
    print("Mesa Jogadores cadastrados\n")

    for indice, jogador in enumerate(jogadores, start=1):
        print(f"Jogador: {indice}: {jogador}")


if __name__ == "__main__":
    main()
