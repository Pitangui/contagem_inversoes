import random
import time
import sys
sys.setrecursionlimit(10**7)

# -------------------------------
# Força Bruta - O(n²)
# -------------------------------
def inversoes_forca_bruta(lista):
    cont = 0
    n = len(lista)
    for i in range(n):
        for j in range(i + 1, n):
            if lista[i] > lista[j]:
                cont += 1
    return cont


# -------------------------------
# Divisão e Conquista - O(n log n)
# -------------------------------
def merge_count(esq, dir):
    i = j = inv = 0
    resultado = []

    while i < len(esq) and j < len(dir):
        if esq[i] <= dir[j]:
            resultado.append(esq[i])
            i += 1
        else:
            resultado.append(dir[j])
            inv += len(esq) - i
            j += 1

    resultado.extend(esq[i:])
    resultado.extend(dir[j:])
    return resultado, inv


def inversoes_divisao_conquista(lista):
    if len(lista) <= 1:
        return lista, 0

    meio = len(lista) // 2
    esq, inv_esq = inversoes_divisao_conquista(lista[:meio])
    dir, inv_dir = inversoes_divisao_conquista(lista[meio:])
    merged, inv_merge = merge_count(esq, dir)

    return merged, inv_esq + inv_dir + inv_merge


# -------------------------------
# Experimento
# -------------------------------
tamanhos = [100, 500, 1000, 2500, 5000, 10000]

print("\nExperimento finalizado.\n")
print("Resultados Finais:\n")
print("--------------------------------------------------------------------------")
print("Tamanho da Lista (n) | Tempo Força-Bruta (s) | Tempo Divisão e Conquista (s)")
print("--------------------------------------------------------------------------")

for n in tamanhos:
    lista = [random.randint(0, n) for _ in range(n)]

    # Força Bruta
    inicio = time.perf_counter()
    inversoes_forca_bruta(lista)
    tempo_fb = time.perf_counter() - inicio

    # Divisão e Conquista
    inicio = time.perf_counter()
    inversoes_divisao_conquista(lista.copy())
    tempo_dc = time.perf_counter() - inicio

    print(f"{n:<22} | {tempo_fb:>20.4f} | {tempo_dc:>26.4f}")

print("--------------------------------------------------------------------------")