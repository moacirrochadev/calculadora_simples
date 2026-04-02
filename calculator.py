def add(a, b):
    return a + b

def sub(a, b):
    return a - b

def mul(a, b):
    return a * b

def div(a, b):
    if b == 0:
        return None  # ou levantar ValueError e tratar no loop
    return a / b

OPERACOES = {
    "adição": add,
    "subtração": sub,
    "multiplicação": mul,
    "divisão": div,
}

if __name__ == "__main__":
    while True:
        op = input("Operação (adição, subtração, multiplicação, divisão, ou 'saida'): ").strip().lower()

        if op == "saida":
            print("Até logo.")
            break

        if op not in OPERACOES:
            print("Operação inválida. Tente de novo.")
            continue

        try:
            a = float(input("Primeiro número: "))
            b = float(input("Segundo número: "))
        except ValueError:
            print("Número inválido.")
            continue

        if op == "divisão" and b == 0:
            print("Erro: divisão por zero.")
            continue

        resultado = OPERACOES[op](a, b)
        print("Resultado:", resultado)