# Divisão e conquista
def mergeandcount(esquerda, direita):
    lista_final = []
    inv_mistas = 0
    i = 0
    j = 0
    tamanho_esquerda = len(esquerda)

    while i < tamanho_esquerda and j < len(direita):
        if esquerda[i] <= direita[j]:
            lista_final.append(esquerda[i])
            i += 1
        else:
            lista_final.append(direita[j])
            inversoes_encontradas = tamanho_esquerda - i
            inv_mistas += inversoes_encontradas
            j += 1

    lista_final.extend(esquerda[i:])
    lista_final.extend(direita[j:])

    return lista_final, inv_mistas


def sortandcount(lista):
    if len(lista) <= 1:
        return lista, 0

    meio = len(lista) // 2
    metade_esquerda = lista[:meio]
    metade_direita = lista[meio:]

    esquerda_ordenada, inv_esquerda = sortandcount(metade_esquerda)
    direita_ordenada, inv_direita = sortandcount(metade_direita)

    lista_final, inv_mistas = mergeandcount(esquerda_ordenada, direita_ordenada)

    total_inversoes = inv_esquerda + inv_direita + inv_mistas
    return lista_final, total_inversoes

# ✅ EXEMPLO DE USO 
lista = [5, 4, 3, 2, 1]
ordenada, inversoes = sortandcount(lista)

print(f"Lista original: {lista}")
print("Lista ordenada:", ordenada)
print("Número de inversões:", inversoes)
