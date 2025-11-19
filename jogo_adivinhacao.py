import random
import os
import time


def limpar_tela():
    # Limpa o console (funciona no Windows e Linux)
    os.system("cls" if os.name == "nt" else "clear")


def escolher_dificuldade():
    while True:
        print("Escolha a dificuldade:")
        print("[1] Fácil   (10 tentativas)")
        print("[2] Médio   (7 tentativas)")
        print("[3] Difícil (5 tentativas)")
        opcao = input("Opção: ").strip()

        if opcao == "1":
            return 10
        elif opcao == "2":
            return 7
        elif opcao == "3":
            return 5
        else:
            print("Opção inválida, tente de novo.\n")


def jogar():
    limpar_tela()
    print("=" * 40)
    print("      JOGO DA ADIVINHAÇÃO")
    print("=" * 40)

    max_tentativas = escolher_dificuldade()
    numero_secreto = random.randint(1, 100)
    tentativas = 0

    print("\nPensei em um número de 1 a 100...")
    print(f"Você tem {max_tentativas} tentativas para acertar!\n")

    while tentativas < max_tentativas:
        palpite_str = input(f"Tentativa {tentativas + 1}: ")

        # validação simples
        if not palpite_str.isdigit():
            print("Digite apenas números inteiros!\n")
            continue

        palpite = int(palpite_str)
        tentativas += 1

        if palpite == numero_secreto:
            print("\n🎉 PARABÉNS! Você acertou!")
            print(f"O número era {numero_secreto}.")
            print(f"Você usou {tentativas} tentativa(s).")
            break
        elif palpite < numero_secreto:
            print("🔼 Meu número é MAIOR que isso.\n")
        else:
            print("🔽 Meu número é MENOR que isso.\n")

        time.sleep(0.5)

    else:
        # Só entra aqui se o while acabar sem break (não acertou)
        print("\n😢 Suas tentativas acabaram...")
        print(f"O número secreto era {numero_secreto}.")

    print("\n" + "=" * 40)
    print("Fim de jogo!\n")


def main():
    while True:
        jogar()
        de_novo = input("Quer jogar novamente? (s/n): ").strip().lower()
        if de_novo != "s":
            print("\nValeu por jogar! 👋")
            break
        limpar_tela()


if __name__ == "__main__":
    main()
