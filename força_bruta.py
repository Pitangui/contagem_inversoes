def contar_inversoes_simples(ranking):

    numero_de_inversoes = 0
    tamanho_lista = len(ranking)

    for i in range(tamanho_lista):
        for j in range(i+1, tamanho_lista):
            # verificando se a ordem dos elementos está invertida em relação à ordem canônica
            if ranking[i] > ranking[j]: # Ordem canônica de referência: [1, 2, 3, 4, 5]
                print(f"Inversão encontrada: {ranking[i]} > {ranking[j]}")
                numero_de_inversoes += 1

    return numero_de_inversoes

# Exemplo de uso
meu_ranking = [3, 1, 2, 5, 4]

print(f"Ranking: {meu_ranking}")

total_inversoes = contar_inversoes_simples(meu_ranking)

print(f"\nAnálise concluída.")
print(f"O ranking {meu_ranking} tem um total de {total_inversoes} inversões.")