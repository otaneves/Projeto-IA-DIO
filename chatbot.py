import json
import os

CAMINHO_BASE = os.path.join(
    os.path.dirname(__file__),
    "..",
    "data",
    "base_conhecimento.json"
)


def carregar_base():
    with open(CAMINHO_BASE, "r", encoding="utf-8") as arquivo:
        return json.load(arquivo)


def buscar_alimento(pergunta):
    base = carregar_base()

    pergunta = pergunta.lower()

    for alimento in base:
        nome = alimento.replace("_", " ")

        if alimento in pergunta or nome in pergunta:
            return alimento, base[alimento]

    return None, None


def responder(pergunta):
    alimento, dados = buscar_alimento(pergunta)

    if dados:
        return f"""
        🍎 Alimento encontrado: {alimento.replace("_", " ").title()}

        Categoria:
        {dados["categoria"]}

        Benefícios:
        {dados["beneficios"]}

        Como consumir:
        {dados["consumo"]}
        """

    return """
        ❌ Desculpe!

        Ainda não tenho informações sobre esse alimento na minha base de conhecimento.

        Você pode perguntar sobre:

        • Banana
        • Aveia
        • Ovo
        • Água
        • Maçã
        • Arroz integral
        """