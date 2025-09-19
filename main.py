#!/usr/bin/env python3
"""
MaxMin Select (Divide and Conquer)
----------------------------------
Encontra simultaneamente o menor e o maior elemento de uma sequência.
A abordagem é recursiva, com divisão em duas metades e combinação em O(1).
A contagem de comparações é retornada para análise de complexidade.

Uso:
  python main.py "3 9 -5 10 7 1 2"
  python main.py              # roda exemplos rápidos
"""
from __future__ import annotations
from typing import Iterable, List, Tuple
import sys

Result = Tuple[int, int, int]  # (min, max, comparacoes)


def maxmin_dc(arr: List[int]) -> Result:
    """
    Implementação recursiva do MaxMin Select (divisão e conquista).
    Retorna (minimo, maximo, comparacoes).

    Regras base:
      - n = 1 -> (x, x) e 0 comparações
      - n = 2 -> compara uma vez e define (min, max), 1 comparação
    Passo de combinação:
      - combina os resultados das metades com 2 comparações:
        min_final = min(min_esq, min_dir)
        max_final = max(max_esq, max_dir)
    """
    n = len(arr)
    if n == 0:
        raise ValueError("A lista não pode ser vazia.")
    if n == 1:
        return arr[0], arr[0], 0
    if n == 2:
        # 1 comparação para ordenar o par (min, max)
        if arr[0] <= arr[1]:
            return arr[0], arr[1], 1
        else:
            return arr[1], arr[0], 1

    mid = n // 2
    minL, maxL, compL = maxmin_dc(arr[:mid])
    minR, maxR, compR = maxmin_dc(arr[mid:])

    # 2 comparações para combinar
    comp = compL + compR + 2
    min_final = minL if minL <= minR else minR
    max_final = maxL if maxL >= maxR else maxR
    return min_final, max_final, comp


def parse_numbers_from_cli(argv: List[str]) -> List[int]:
    """
    Converte a linha de comando em uma lista de inteiros.
    Aceita string única com números separados por espaços.
    """
    if len(argv) == 0:
        return []
    if len(argv) == 1:
        # um único argumento: "1 2 3"
        return [int(x) for x in argv[0].strip().split() if x.strip()]
    # vários argumentos: 1 2 3
    return [int(x) for x in argv]


def demo():
    cases = [
        [3, 9, -5, 10, 7, 1, 2],
        [42],
        [2, 1],
        [5, 3, 8, 6, 1, 9, -2, 4],
        [10, 9, 8, 7, 6, 5, 4, 3, 2, 1],
    ]
    for arr in cases:
        mn, mx, c = maxmin_dc(arr)
        print(f"Entrada: {arr}")
        print(f"min={mn}, max={mx}, comparacoes={c}")
        print("-" * 40)


if __name__ == "__main__":
    nums = parse_numbers_from_cli(sys.argv[1:])
    if nums:
        mn, mx, c = maxmin_dc(nums)
        print(f"min={mn}, max={mx}, comparacoes={c}")
    else:
        demo()
# placeholder main.py (original was created previously)
