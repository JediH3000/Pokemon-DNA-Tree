import pandas as pd
import numpy as np

def score_similarity(p1, p2):
    score = 0

    # Types
    score += sum([1 for t in p1['types'] if t in p2['types']])

    # Abilities
    for ab in p1['abilities']:
        if ab in p2['abilities']:
            score += 1
    if p1['hidden_ability'] and p1['hidden_ability'] == p2['hidden_ability']:
        score += 2

    # Egg Groups
    score += len(set(p1['egg_groups']) & set(p2['egg_groups']))

    # Shape
    if p1['shape'] == p2['shape']:
        score += 1

    # Moves
    for m1 in p1['moves']:
        m2 = next((m for m in p2['moves'] if m['name'] == m1['name']), None)
        if m2:
            score += 1
            if m1['method'] == m2['method']:
                score += 2
                if m1['method'] == 'level-up':
                    score += 3
                    if m1['level'] == m2['level']:
                        score += 1
    return score

def score_similarity_matrix(pokemon_list):
    names = [p['name'] for p in pokemon_list]
    matrix = np.zeros((len(pokemon_list), len(pokemon_list)))

    for i, p1 in enumerate(pokemon_list):
        for j, p2 in enumerate(pokemon_list):
            if i == j:
                matrix[i][j] = 0
            else:
                sim_score = score_similarity(p1, p2)
                distance = 1 / (1 + sim_score)
                matrix[i][j] = distance

    return pd.DataFrame(matrix, index=names, columns=names)