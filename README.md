# Calculadora simples

Calculadora em linha de comando em Python: quatro operações aritméticas básicas com dois operandos.

## Funções

| Função | Descrição |
|--------|-----------|
| `add(a, b)` | Soma `a` e `b`. |
| `sub(a, b)` | Subtrai `b` de `a`. |
| `mul(a, b)` | Multiplica `a` por `b`. |
| `div(a, b)` | Divide `a` por `b`. Se `b` for zero, retorna `None` (o programa interativo trata divisão por zero antes de chamar a função). |

O dicionário `OPERACOES` associa os nomes em português usados no menu às funções acima:

- `adição` → `add`
- `subtração` → `sub`
- `multiplicação` → `mul`
- `divisão` → `div`

## Como usar

No diretório do projeto:

```bash
python3 calculator.py
```

Digite o nome da operação (`adição`, `subtração`, `multiplicação` ou `divisão`), depois os dois números quando solicitado. Para encerrar, digite `saida`. Entradas inválidas (operação desconhecida ou texto que não é número) geram mensagem de erro e o programa pede nova entrada.

## Testes

Os testes estão em `test_calculator.py` e usam o módulo `unittest` da biblioteca padrão.

Para executar todos os testes com saída detalhada:

```bash
python3 -m unittest test_calculator -v
```

Para rodar um único caso (exemplo: testes da função `add`):

```bash
python3 -m unittest test_calculator.TestAdd -v
```

Os testes cobrem as funções com inteiros, negativos, floats e casos especiais (por exemplo divisão por zero em `div`), o dicionário `OPERACOES` e o fluxo do script com entrada simulada via subprocess.
