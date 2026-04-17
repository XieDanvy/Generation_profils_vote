import random

from Exercice_8 import distance_hamming, distance_spearman
from Exercice_12 import u1_ordres


# Calcule ũ2*(p) pour un profil de votes par approbations.
# Trouve deux bulletins consensus (un par cluster) qui minimisent
# la somme des distances de Hamming via l'algorithme k-means (k=2).
# L'algorithme est relancé nb_relances fois pour éviter les optima locaux.
# p           : liste de n bulletins d'approbation (listes de 0 et 1)
# nb_relances : int, nombre de relances du k-means pour éviter les optima locaux
# return      : float, meilleure valeur ũ2*(p) trouvée
def u2_approbations(p, nb_relances):
    # Vérification que le profil n'est pas vide
    if not p:
        raise ValueError("Le profil p ne peut pas être vide.")
    # Vérification qu'il y a au moins 2 bulletins pour former 2 clusters
    if len(p) < 2:
        raise ValueError("Le profil doit contenir au moins 2 bulletins pour former 2 clusters.")
    # Vérification que nb_relances est un entier strictement positif
    if not isinstance(nb_relances, int) or nb_relances <= 0:
        raise ValueError("nb_relances doit être un entier strictement positif.")
    # Vérification que tous les bulletins ont la même longueur
    m = len(p[0])
    if any(len(a) != m for a in p):
        raise ValueError("Tous les bulletins doivent avoir le même nombre de candidates.")
    # Vérification que les bulletins ne contiennent que des 0 et des 1
    if any(v not in (0, 1) for a in p for v in a):
        raise ValueError("Les bulletins d'approbation ne doivent contenir que des 0 ou des 1.")

    u2_sol_approb = float('inf')  # meilleure valeur trouvée, initialisée à +inf

    for _ in range(nb_relances):
        # Initialisation : deux bulletins distincts tirés aléatoirement dans p
        r1 = random.randint(0, len(p) - 1)
        r2 = random.randint(0, len(p) - 1)
        while r1 == r2:
            r2 = random.randint(0, len(p) - 1)

        c1 = list(p[r1])     # centroïde du cluster 1 (copie indépendante)
        c2 = list(p[r2])     # centroïde du cluster 2 (copie indépendante)
        clusters_old = None  # mémorise l'état du cluster 1 à l'itération précédente

        # Boucle k-means : répéter jusqu'à stabilité des clusters
        while True:
            cluster1, cluster2 = [], []

            # Étape d'affectation : chaque votante rejoint le cluster
            # dont le centroïde est le plus proche (distance de Hamming)
            for a in p:
                if distance_hamming(a, c1) <= distance_hamming(a, c2):
                    cluster1.append(a)
                else:
                    cluster2.append(a)

            # Condition d'arrêt : les clusters n'ont pas changé depuis la dernière itération
            if cluster1 == clusters_old:
                break
            clusters_old = list(cluster1)  # sauvegarde de l'état actuel du cluster 1

            # Garde : si un cluster est vide, on arrête pour éviter une division par zéro
            if not cluster1 or not cluster2:
                break

            # Étape de mise à jour des centroïdes : valeur majoritaire bit par bit
            for j in range(len(c1)):
                c1[j] = 1 if sum(1 for a in cluster1 if a[j] == 1) / len(cluster1) > 0.5 else 0
                c2[j] = 1 if sum(1 for a in cluster2 if a[j] == 1) / len(cluster2) > 0.5 else 0

        # Calcul du coût total : somme des distances de chaque bulletin à son centroïde
        cout = (sum(distance_hamming(c1, a) for a in cluster1)
              + sum(distance_hamming(c2, a) for a in cluster2))

        # On garde le meilleur résultat sur toutes les relances
        if cout < u2_sol_approb:
            u2_sol_approb = cout

    return u2_sol_approb


# Calcule ũ2*(p) pour un profil de votes par ordres totaux.
# Trouve deux classements consensus (un par cluster) qui minimisent
# la somme des distances de Spearman via l'algorithme k-means (k=2).
# La mise à jour des centroïdes utilise u1_ordres (algorithme hongrois).
# L'algorithme est relancé nb_relances fois pour éviter les optima locaux.
# p           : liste de n bulletins d'ordres totaux (permutations de 1 à m)
# nb_relances : int, nombre de relances du k-means pour éviter les optima locaux
# return      : float, meilleure valeur ũ2*(p) trouvée
def u2_ordres(p, nb_relances):
    # Vérification que le profil n'est pas vide
    if not p:
        raise ValueError("Le profil p ne peut pas être vide.")
    # Vérification qu'il y a au moins 2 bulletins pour former 2 clusters
    if len(p) < 2:
        raise ValueError("Le profil doit contenir au moins 2 bulletins pour former 2 clusters.")
    # Vérification que nb_relances est un entier strictement positif
    if not isinstance(nb_relances, int) or nb_relances <= 0:
        raise ValueError("nb_relances doit être un entier strictement positif.")
    # Vérification que chaque bulletin est une permutation valide de 1 à m
    m = len(p[0])
    for a in p:
        if sorted(a) != list(range(1, m + 1)):
            raise ValueError(
                f"Chaque bulletin doit être une permutation de 1 à {m}. Bulletin invalide : {a}"
            )

    u2_sol_ordres = float('inf')  # meilleure valeur trouvée, initialisée à +inf

    for _ in range(nb_relances):
        # Initialisation : deux classements distincts tirés aléatoirement dans p
        r1 = random.randint(0, len(p) - 1)
        r2 = random.randint(0, len(p) - 1)
        while r1 == r2:
            r2 = random.randint(0, len(p) - 1)

        c1 = list(p[r1])     # centroïde du cluster 1 (copie indépendante)
        c2 = list(p[r2])     # centroïde du cluster 2 (copie indépendante)
        clusters_old = None  # mémorise l'état du cluster 1 à l'itération précédente

        # Boucle k-means : répéter jusqu'à stabilité des clusters
        while True:
            cluster1, cluster2 = [], []

            # Étape d'affectation : chaque votante rejoint le cluster
            # dont le centroïde est le plus proche (distance de Spearman)
            for a in p:
                if distance_spearman(a, c1) <= distance_spearman(a, c2):
                    cluster1.append(a)
                else:
                    cluster2.append(a)

            # Condition d'arrêt : les clusters n'ont pas changé depuis la dernière itération
            if cluster1 == clusters_old:
                break
            clusters_old = list(cluster1)  # sauvegarde de l'état actuel du cluster 1

            # Garde : si un cluster est vide, on arrête pour éviter une division par zéro
            if not cluster1 or not cluster2:
                break

            # Étape de mise à jour des centroïdes via u1_ordres (algorithme hongrois)
            c1, _ = u1_ordres(cluster1)  # bulletin consensus optimal du cluster 1
            c2, _ = u1_ordres(cluster2)  # bulletin consensus optimal du cluster 2

        # Calcul du coût total : somme des distances de Spearman de chaque bulletin à son centroïde
        cout = (sum(distance_spearman(c1, a) for a in cluster1)
              + sum(distance_spearman(c2, a) for a in cluster2))

        # On garde le meilleur résultat sur toutes les relances
        if cout < u2_sol_ordres:
            u2_sol_ordres = cout

    return u2_sol_ordres


