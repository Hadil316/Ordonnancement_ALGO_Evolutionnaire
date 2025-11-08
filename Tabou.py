import random
from collections import deque

def calculer_temps_total(solution, matrice_temps):
    temps_total = 0
    for i in range(len(solution) - 1):
        temps_total += matrice_temps[solution[i]][solution[i + 1]]
    return temps_total

def generer_voisins(solution):
    voisins = []
    for i in range(len(solution)):
        for j in range(i + 1, len(solution)):
            voisin = solution[:]
            voisin[i], voisin[j] = voisin[j], voisin[i]
            voisins.append(voisin)
    return voisins

def tabu_search(matrice_temps, nombre_iterations, taille_tabu):
    n = len(matrice_temps)
    solution_actuelle = list(range(n))
    random.shuffle(solution_actuelle)

    meilleure_solution = solution_actuelle[:]
    meilleur_temps = calculer_temps_total(solution_actuelle, matrice_temps)

    tabu_list = deque(maxlen=taille_tabu)

    for _ in range(nombre_iterations):
        voisins = generer_voisins(solution_actuelle)
        voisins = [v for v in voisins if v not in tabu_list]
        if not voisins:
            break

        solution_actuelle = min(voisins,
                                key=lambda x: calculer_temps_total(x, matrice_temps))
        temps_actuel = calculer_temps_total(solution_actuelle, matrice_temps)

        tabu_list.append(solution_actuelle)

        if temps_actuel < meilleur_temps:
            meilleure_solution = solution_actuelle[:]
            meilleur_temps = temps_actuel

    return meilleure_solution, meilleur_temps


# Exemple : matrice de temps d’enchaînement entre 6 tâches
matrice_temps = [
    [0, 3, 5, 2, 8, 6],
    [4, 0, 2, 7, 3, 4],
    [6, 2, 0, 4, 6, 5],
    [5, 4, 7, 0, 3, 9],
    [6, 6, 4, 3, 0, 2],
    [7, 5, 8, 6, 2, 0]
]

sol, temps = tabu_search(matrice_temps, 200, 20)

print("Ordonnancement optimal trouvé :", sol)
print("Temps minimal :", temps)