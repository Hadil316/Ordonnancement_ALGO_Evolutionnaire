import random

# matrice_retards[i][j] = coût si la tâche j vient après i
def calculer_cout_total(solution, matrice_retards):
    cout_total = sum(matrice_retards[solution[i]][solution[i+1]] for i in range(len(solution)-1))
    return cout_total

def generer_population_initiale(taille_population, nombre_taches):
    population = []
    for _ in range(taille_population):
        individu = list(range(nombre_taches))
        random.shuffle(individu)
        population.append(individu)
    return population

def fitness(individu, matrice_retards):
    return 1 / (calculer_cout_total(individu, matrice_retards) + 1)

def selection_roulette(population, matrice_retards):
    fitness_values = [fitness(ind, matrice_retards) for ind in population]
    total_fitness = sum(fitness_values)
    pick = random.uniform(0, total_fitness)
    current = 0
    for i, ind in enumerate(population):
        current += fitness_values[i]
        if current >= pick:
            return ind[:]
    return population[-1][:]

def selection_par_rang(population, matrice_retards):
    population_triee = sorted(population, key=lambda ind: calculer_cout_total(ind, matrice_retards))
    n = len(population)
    rangs = list(range(n, 0, -1))
    total = sum(rangs)
    pick = random.uniform(0, total)
    current = 0
    for i, ind in enumerate(population_triee):
        current += rangs[i]
        if current >= pick:
            return ind[:]
    return population_triee[-1][:]

def croisement_un_point(parent1, parent2):
    n = len(parent1)
    point = random.randint(1, n-2)
    enfant1 = parent1[:point] + [t for t in parent2 if t not in parent1[:point]]
    enfant2 = parent2[:point] + [t for t in parent1 if t not in parent2[:point]]
    return enfant1, enfant2

def croisement_deux_points(parent1, parent2):
    n = len(parent1)
    pt1, pt2 = sorted(random.sample(range(1, n), 2))
    segment = parent1[pt1:pt2]
    reste = [t for t in parent2 if t not in segment]
    enfant1 = reste[:pt1] + segment + reste[pt1:]
    segment2 = parent2[pt1:pt2]
    reste2 = [t for t in parent1 if t not in segment2]
    enfant2 = reste2[:pt1] + segment2 + reste2[pt1:]
    return enfant1, enfant2

def croisement_uniforme(parent1, parent2):
    n = len(parent1)
    mask = [random.randint(0,1) for _ in range(n)]
    enfant1 = [None]*n
    enfant2 = [None]*n
    for i in range(n):
        if mask[i]==1:
            enfant1[i]=parent1[i]
            enfant2[i]=parent2[i]
    idx=0
    for t in parent2:
        if t not in enfant1:
            while enfant1[idx] is not None: idx+=1
            enfant1[idx]=t
    idx=0
    for t in parent1:
        if t not in enfant2:
            while enfant2[idx] is not None: idx+=1
            enfant2[idx]=t
    return enfant1, enfant2

def mutation(individu):
    i, j = random.sample(range(len(individu)), 2)
    individu[i], individu[j] = individu[j], individu[i]
    return individu

def algorithme_genetique(matrice_retards, taille_population, nombre_iterations, proba_mutation, type_croisement, type_selection):
    nombre_taches = len(matrice_retards)
    population = generer_population_initiale(taille_population, nombre_taches)

    meilleure_solution = None
    meilleur_cout = float('inf')

    for _ in range(nombre_iterations):
        nouvelle_population = []
        while len(nouvelle_population) < taille_population:
            parent1 = selection_roulette(population, matrice_retards) if type_selection == 'roulette' else selection_par_rang(population, matrice_retards)
            parent2 = selection_roulette(population, matrice_retards) if type_selection == 'roulette' else selection_par_rang(population, matrice_retards)

            if type_croisement == 'un_point':
                enfant1, enfant2 = croisement_un_point(parent1, parent2)
            elif type_croisement == 'deux_points':
                enfant1, enfant2 = croisement_deux_points(parent1, parent2)
            else:
                enfant1, enfant2 = croisement_uniforme(parent1, parent2)

            if random.random() < proba_mutation: enfant1 = mutation(enfant1)
            if random.random() < proba_mutation: enfant2 = mutation(enfant2)

            nouvelle_population.extend([enfant1, enfant2])

        population = nouvelle_population[:taille_population]

        for ind in population:
            cout = calculer_cout_total(ind, matrice_retards)
            if cout < meilleur_cout:
                meilleure_solution = ind[:]
                meilleur_cout = cout

    return meilleure_solution, meilleur_cout


# -----------------------
# Interface Utilisateur 🔥
# -----------------------
print("\n=== Configuration Utilisateur ===")
type_selection = input("Sélection (roulette/rang) : ")
type_croisement = input("Croisement (un_point/deux_points/uniforme) : ")
taille_population = int(input("Taille Population : "))
nombre_iterations = int(input("Nombre d'itérations : "))
proba_mutation = float(input("Probabilité Mutation (ex: 0.1) : "))

# Exemple test par défaut
matrice_retards = [
    [0,3,2,7,4],
    [3,0,6,2,5],
    [2,6,0,4,3],
    [7,2,4,0,6],
    [4,5,3,6,0]
]

meilleure_solution, meilleur_cout = algorithme_genetique(
    matrice_retards, taille_population, nombre_iterations,
    proba_mutation, type_croisement, type_selection
)

print("\n=== Résultat Final ===")
print("Sélection utilisée :", type_selection)
print("Croisement utilisé :", type_croisement)
print("Meilleur Ordre :", meilleure_solution)
print("Coût Minimal :", meilleur_cout)