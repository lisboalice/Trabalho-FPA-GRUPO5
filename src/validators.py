from dataclasses import dataclass

D_MINIMO = 1
D_MAXIMO = 10
TAMANHO_MINIMO_SEQUENCIA = 1 
TAMANHO_MAXIMO_SEQUENCIA = 80

class ErroEntradaInvalida(Exception):
    """Erro que é lançado quando a entrada não respeita as regras do roteiro do trabalho."""

@dataclass
class ParDados:
        helena: str
        marcus: str

def validar_d(valor_bruto: str) -> int:

    valor_bruto = valor_bruto.strip()

    if not valor_bruto:
        raise ErroEntradaInvalida(
            "A primeira linha não pode estar vazia, ela deve conter o número de conjuntos de dados."
        )
        
    if not valor_bruto.lstrip("-").isdigit():
        raise ErroEntradaInvalida(
            f"O valor de D informado foi '{valor_bruto}', mas D deve ser um número inteiro."
        )
        
    d = int(valor_bruto)

    if d < D_MINIMO:
        raise ErroEntradaInvalida(
            f"O valor de D informado foi '{d}', mas D deve ser maior ou igual a {D_MINIMO}."
        )
        
    if d > D_MAXIMO:
        raise ErroEntradaInvalida(
            f"O valor de D informado foi '{d}', mas D deve ser menor ou igual a {D_MAXIMO}."
        )
        
    return d
    
def validar_sequencia(sequencia: str, rotulo: str, numero_pares: int) -> None:

    contexto_erro = f"Conjunto: {numero_pares}, sequência de {rotulo}"

    if sequencia is None:
        raise ErroEntradaInvalida(f"'{contexto_erro}': a sequência não foi informada.")
    
    tamanho_sequencia = len(sequencia)

    if tamanho_sequencia < TAMANHO_MINIMO_SEQUENCIA:
         raise ErroEntradaInvalida(
              f"'{contexto_erro}': a sequência está vazia. O tamanho mínimo é {TAMANHO_MINIMO_SEQUENCIA} caractere."            
         )
    
    if tamanho_sequencia > TAMANHO_MAXIMO_SEQUENCIA:
         raise ErroEntradaInvalida(
         f"'{contexto_erro}': a sequência tem '{tamanho_sequencia}' caracteres, mas o tamanho máximo é {TAMANHO_MAXIMO_SEQUENCIA} caracteres."
         )
    

    posicoes_invalidas = [
        (indice, caractere)
        for indice, caractere in enumerate(sequencia)
        if not ("a" <= caractere <= "z")
    ]

    if posicoes_invalidas:
         primeira_posicao, primeiro_caractere = posicoes_invalidas[0]
         raise ErroEntradaInvalida(
              f"'{contexto_erro}': caractere inválido '{primeiro_caractere}' na posição '{primeira_posicao + 1}'. São permitidas apenas letras minúsculas de 'a' a 'z', sem espaços, números, letras maiúsculas ou caracteres especiais." 
         )

def parsear_e_validar_entrada(entrada_bruta: str) -> list[ParDados]:
     
    linhas = entrada_bruta.splitlines()

    if not linhas:
        raise ErroEntradaInvalida("A entrada não pode estar vazia.")
     
    d = validar_d(linhas[0])

    linhas_restantes = linhas[1:]
    linhas_esperadas = d * 2

    if len(linhas_restantes) < linhas_esperadas:
        raise ErroEntradaInvalida(
            f"Foram encontradas '{len(linhas_restantes)}', mas eram esperadas '{linhas_esperadas}' linhas de sequências (2 por conjunto, para D = {d})."
        )
     
    pares: list[ParDados] = []

    for indice in range(d):
        numero_pares = indice + 1
        helena = linhas_restantes[indice * 2].strip()
        marcus = linhas_restantes[indice * 2 + 1].strip()

        validar_sequencia(helena, "Helena", numero_pares)
        validar_sequencia(marcus, "Marcus", numero_pares)

        pares.append(ParDados(helena=helena, marcus=marcus))

    return pares