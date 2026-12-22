"""Interface de linha de comando da calculadora."""

import sys

from calculator import calcular


class Estilo:
    """Cores ANSI usadas somente quando o terminal oferece suporte."""

    RESET = "\033[0m"
    NEGRITO = "\033[1m"
    AZUL = "\033[94m"
    VERDE = "\033[92m"
    AMARELO = "\033[93m"
    VERMELHO = "\033[91m"
    CINZA = "\033[90m"


def formatar_numero(valor):
    """Evita exibir casas decimais desnecessárias."""
    return f"{valor:.12g}"


def imprimir_cabecalho(colorido=True):
    estilo = Estilo if colorido else type(
        "SemEstilo", (), {atributo: "" for atributo in vars(Estilo) if atributo.isupper()}
    )

    print()
    print(f"{estilo.AZUL}{estilo.NEGRITO}╭────────────────────────────────────╮{estilo.RESET}")
    print(f"{estilo.AZUL}{estilo.NEGRITO}│          CALCULADORA CLI           │{estilo.RESET}")
    print(f"{estilo.AZUL}{estilo.NEGRITO}╰────────────────────────────────────╯{estilo.RESET}")
    print(f"{estilo.CINZA}  Operações disponíveis: +  -  *  /{estilo.RESET}")
    print(f"{estilo.CINZA}  Digite 'sair' a qualquer momento para encerrar.{estilo.RESET}")
    print()


def ler_numero(mensagem):
    """Solicita um número até que a entrada seja válida."""
    while True:
        entrada = input(mensagem).strip()

        if entrada.lower() == "sair":
            raise KeyboardInterrupt

        try:
            return float(entrada)
        except ValueError:
            print(f"{Estilo.AMARELO}Entrada inválida. Informe um número.{Estilo.RESET}")


def main():
    colorido = sys.stdout.isatty()
    if not colorido:
        for atributo in ("RESET", "NEGRITO", "AZUL", "VERDE", "AMARELO", "VERMELHO", "CINZA"):
            setattr(Estilo, atributo, "")

    imprimir_cabecalho(colorido)

    while True:
        try:
            entrada = input(f"{Estilo.NEGRITO} Primeiro número: {Estilo.RESET}").strip()

            if entrada.lower() == "sair":
                break

            a = float(entrada)
            operador = input(f"{Estilo.NEGRITO} Operador (+ - * /): {Estilo.RESET}").strip()
            b = ler_numero(f"{Estilo.NEGRITO} Segundo número: {Estilo.RESET}")

            resultado = calcular(a, operador, b)
            print(
                f"\n{Estilo.VERDE}{Estilo.NEGRITO}  Resultado: "
                f"{formatar_numero(resultado)}{Estilo.RESET}\n"
            )

        except ValueError as erro:
            print(f"\n{Estilo.VERMELHO}  Erro: {erro}{Estilo.RESET}\n")
        except (KeyboardInterrupt, EOFError):
            print(f"\n{Estilo.CINZA}\n  Calculadora encerrada. Até mais!{Estilo.RESET}")
            return

    print(f"\n{Estilo.CINZA}  Calculadora encerrada. Até mais!{Estilo.RESET}")


if __name__ == "__main__":
    main()
