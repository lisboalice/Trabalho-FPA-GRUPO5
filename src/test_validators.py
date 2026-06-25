"""
Testes do modulo validators.py.

Execucao: python test_validators.py
"""

import validators


def esperar_erro(funcao, *args, mensagem_contem=None):
    """Utilitario: garante que a funcao lanca ErroEntradaInvalida."""
    try:
        funcao(*args)
    except validators.ErroEntradaInvalida as erro:
        if mensagem_contem and mensagem_contem not in str(erro):
            raise AssertionError(
                f"Mensagem incorreta.\n"
                f"  Esperava conter : '{mensagem_contem}'\n"
                f"  Mensagem real   : '{erro}'"
            )
        return
    raise AssertionError(
        f"Esperava ErroEntradaInvalida, mas nenhum erro foi lancado em '{funcao.__name__}'"
    )


# ---------------------------------------------------------------------------
# Testes de validar_d
# ---------------------------------------------------------------------------

def testar_d_valido_minimo():
    assert validators.validar_d("1") == validators.D_MINIMO


def testar_d_valido_maximo():
    assert validators.validar_d(f"{validators.D_MAXIMO}") == validators.D_MAXIMO


def testar_d_com_espacos_em_branco():
    assert validators.validar_d("  5  ") == 5


def testar_d_vazio():
    esperar_erro(validators.validar_d, "", mensagem_contem="não pode estar vazia")


def testar_d_nao_numerico():
    esperar_erro(validators.validar_d, "abc", mensagem_contem="número inteiro")


def testar_d_zero():
    esperar_erro(validators.validar_d, "0", mensagem_contem=f"maior ou igual a {validators.D_MINIMO}")


def testar_d_negativo():
    esperar_erro(validators.validar_d, "-1", mensagem_contem=f"maior ou igual a {validators.D_MINIMO}")


def testar_d_acima_do_limite():
    esperar_erro(validators.validar_d, "11", mensagem_contem=f"menor ou igual a {validators.D_MAXIMO}")


# ---------------------------------------------------------------------------
# Testes de validar_sequencia
# ---------------------------------------------------------------------------

def testar_sequencia_valida_helena():
    validators.validar_sequencia("ijkijkii", "Helena", 1)  # nao deve lancar erro


def testar_sequencia_valida_marcus():
    validators.validar_sequencia("ikjikji", "Marcus", 1)  # nao deve lancar erro


def testar_sequencia_valida_tamanho_maximo():
    sequencia = "a" * validators.TAMANHO_MAXIMO_SEQUENCIA
    validators.validar_sequencia(sequencia, "Helena", 1)  # nao deve lancar erro


def testar_sequencia_vazia():
    esperar_erro(validators.validar_sequencia, "", "Helena", 1, mensagem_contem="vazia")


def testar_sequencia_vazia_aponta_contexto():
    esperar_erro(validators.validar_sequencia, "", "Helena", 1, mensagem_contem="Conjunto: 1")


def testar_sequencia_acima_de_80_caracteres():
    sequencia_longa = "a" * (validators.TAMANHO_MAXIMO_SEQUENCIA + 1)
    esperar_erro(
        validators.validar_sequencia, sequencia_longa, "Marcus", 2,
        mensagem_contem=f"{validators.TAMANHO_MAXIMO_SEQUENCIA + 1}"
    )


def testar_sequencia_acima_de_80_aponta_maximo():
    sequencia_longa = "a" * (validators.TAMANHO_MAXIMO_SEQUENCIA + 1)
    esperar_erro(
        validators.validar_sequencia, sequencia_longa, "Marcus", 2,
        mensagem_contem=f"{validators.TAMANHO_MAXIMO_SEQUENCIA} caracteres"
    )


def testar_sequencia_com_letra_maiuscula():
    esperar_erro(
        validators.validar_sequencia, "abcD", "Helena", 1,
        mensagem_contem="caractere inválido"
    )


def testar_sequencia_com_letra_maiuscula_aponta_posicao():
    esperar_erro(
        validators.validar_sequencia, "abcD", "Helena", 1,
        mensagem_contem="posição '4'"
    )


def testar_sequencia_com_numero():
    esperar_erro(
        validators.validar_sequencia, "abc1", "Marcus", 3,
        mensagem_contem="caractere inválido"
    )


def testar_sequencia_com_espaco():
    esperar_erro(
        validators.validar_sequencia, "ab c", "Helena", 1,
        mensagem_contem="caractere inválido"
    )


def testar_sequencia_aponta_conjunto_correto():
    esperar_erro(
        validators.validar_sequencia, "abc!", "Marcus", 5,
        mensagem_contem="Conjunto: 5"
    )


def testar_sequencia_aponta_rotulo_correto():
    esperar_erro(
        validators.validar_sequencia, "ABC", "Marcus", 1,
        mensagem_contem="Marcus"
    )


# ---------------------------------------------------------------------------
# Testes de parsear_e_validar_entrada
# ---------------------------------------------------------------------------

def testar_entrada_do_roteiro():
    entrada = "1\nijkijkii\nikjikji"
    pares = validators.parsear_e_validar_entrada(entrada)
    assert len(pares) == 1
    assert isinstance(pares[0], validators.ParDados)
    assert pares[0].helena == "ijkijkii"
    assert pares[0].marcus == "ikjikji"


def testar_entrada_multiplos_conjuntos():
    entrada = "2\nabc\ndef\nghi\njkl"
    pares = validators.parsear_e_validar_entrada(entrada)
    assert len(pares) == 2
    assert pares[0].helena == "abc"
    assert pares[0].marcus == "def"
    assert pares[1].helena == "ghi"
    assert pares[1].marcus == "jkl"


def testar_entrada_vazia():
    esperar_erro(validators.parsear_e_validar_entrada, "", mensagem_contem="vazia")


def testar_entrada_com_linhas_faltando():
    entrada = "2\nabc\ndef"  # D=2 mas so tem 1 par de sequencias
    esperar_erro(validators.parsear_e_validar_entrada, entrada, mensagem_contem="eram esperadas")


def testar_entrada_sequencia_invalida_no_segundo_conjunto():
    entrada = "2\nabc\ndef\nGHI\njkl"  # segundo conjunto tem maiusculas em Helena
    esperar_erro(
        validators.parsear_e_validar_entrada, entrada,
        mensagem_contem="Conjunto: 2"
    )


# ---------------------------------------------------------------------------
# Execucao direta
# ---------------------------------------------------------------------------

if __name__ == "__main__":
    testes = [
        valor for nome, valor in list(globals().items())
        if nome.startswith("testar_")
    ]

    aprovados = 0
    falhas = 0

    for teste in testes:
        try:
            teste()
            print(f"  OK     {teste.__name__}")
            aprovados += 1
        except AssertionError as erro:
            print(f"  FALHOU {teste.__name__}")
            print(f"         {erro}")
            falhas += 1

    print(f"\n{aprovados}/{len(testes)} testes passaram.")

    if falhas:
        raise SystemExit(1)