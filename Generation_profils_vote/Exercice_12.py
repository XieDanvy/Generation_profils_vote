from scipy.optimize import linear_sum_assignment
import numpy as np

# Calcul de u1*(p) pour les votes par approbations et par ordres totaux
# u1*(p) = coût du bulletin consensus optimal pour l'ensemble des votantes


# p : liste de n bulletins d'approbation, chaque bulletin est une liste de 0 et 1
# return : u1_sol_approb (int), valeur optimale u1*(p)
def u1_approbations(p):
    # Vérification que le profil n'est pas vide
    if not p:
        raise ValueError("Le profil p ne peut pas être vide.")
    # Vérification que tous les bulletins ont la même longueur
    m = len(p[0])
    if any(len(a) != m for a in p):
        raise ValueError("Tous les bulletins doivent avoir le même nombre de candidates.")
    # Vérification que les bulletins ne contiennent que des 0 et des 1
    if any(v not in (0, 1) for a in p for v in a):
        raise ValueError("Les bulletins d'approbation ne doivent contenir que des 0 ou des 1.")

    n = len(p)         # nombre de votantes
    m = len(p[0])      # nombre de candidates
    u1_sol_approb = 0  # valeur optimale u1*(p), initialisée à 0

    for j in range(m):
        n1 = sum(1 for a in p if a[j] == 1)  # nombre de votantes approuvant la candidate j
        n0 = n - n1                            # nombre de votantes n'approuvant pas la candidate j
        u1_sol_approb += min(n0, n1)           # coût optimal : on choisit la valeur majoritaire

    return u1_sol_approb


# p      : liste de n bulletins d'ordres totaux, chaque bulletin est une permutation de 1 à m
# return : bulletin (list), bulletin consensus optimal
#          u1_sol_ordres (float), valeur optimale u1*(p)
def u1_ordres(p):
    # Vérification que le profil n'est pas vide
    if not p:
        raise ValueError("Le profil p ne peut pas être vide.")
    # Vérification que chaque bulletin est une permutation valide de 1 à m
    m = len(p[0])
    for a in p:
        if sorted(a) != list(range(1, m + 1)):
            raise ValueError(
                f"Chaque bulletin doit être une permutation de 1 à {m}. Bulletin invalide : {a}"
            )

    m = len(p[0])  # nombre de candidates

    # Construction de la matrice de coût C de taille m×m
    # C[r][j] = coût d'attribuer le rang (r+1) à la candidate j
    #         = somme des écarts de rang sur tous les bulletins du profil
    C = [[0 for _ in range(m)] for _ in range(m)]

    for r in range(m):
        for j in range(m):
            for a in p:
                C[r][j] += abs((r + 1) - a[j])  # écart entre rang candidat et rang réel

    C = np.array(C)                               # conversion en tableau numpy
    lignes, colonnes = linear_sum_assignment(C)   # résolution du couplage parfait de poids minimum

    # Reconstruction du bulletin consensus optimal
    bulletin = [0] * m
    for k in range(m):
        bulletin[colonnes[k]] = lignes[k] + 1    # la candidate colonnes[k] reçoit le rang lignes[k]+1

    u1_sol_ordres = C[lignes, colonnes].sum()    # coût total optimal = u1*(p)

    return  bulletin,u1_sol_ordres



