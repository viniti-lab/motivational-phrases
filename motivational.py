import random

# Lista com frases motivacionais para inspirar o usuário

frases = [
    "Acredite em você e todo o resto virá.",
    "O sucesso é a soma de pequenos esforços repetidos dia após dia.",
    "Não pare até se orgulhar.",
    "Você é mais forte do que imagina.",
    "A única limitação que existe é a que você coloca em sua mente.",
    "Transforme seus sonhos em planos e seus planos em realidade.",
    "Faça o que você pode, com o que tem, onde estiver.",
    "A persistência é o caminho do êxito."
]

def gerar_frase():
    return random.choice(frases)

def main():
    print("🌟 Frase Motivacional do Dia 🌟")
    print(gerar_frase())

# Verifica se o arquivo está sendo executado diretamente (e não importado)

if __name__ == "__main__":
    main()
