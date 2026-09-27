from chatbot import responder


def menu():
    print("=" * 50)
    print("🤖 NUTRIBOT IA")
    print("Assistente Virtual de Alimentação Saudável")
    print("=" * 50)
    print("Digite uma pergunta ou escreva SAIR para finalizar.\n")


def iniciar_chat():
    menu()

    while True:
        pergunta = input("Você: ")

        if pergunta.lower() == "sair":
            print("\nNutriBot IA: Até logo! Cuide da sua alimentação. 😊")
            break

        resposta = responder(pergunta)

        print("\nNutriBot IA:")
        print(resposta)
        print("-" * 50)


if __name__ == "__main__":
    iniciar_chat()