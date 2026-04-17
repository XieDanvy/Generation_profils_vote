from Exercice_12 import u1_approbations, u1_ordres
from Exercice_13 import u2_approbations, u2_ordres


# Calcule la mesure de polarisation φ_dH pour un profil de votes par approbations.
# φ_dH mesure l'écart entre le coût d'un consensus global (u1*)
# et le coût de deux consensus par cluster (ũ2*).
# Une valeur élevée indique une forte polarisation.
# Formule : φ_dH(p) = (2 / (n × m)) × (u1*(p) - ũ2*(p))
# p          : liste de n bulletins d'approbation (listes de 0 et 1)
# nb_relance : int, nombre de relances du k-means pour le calcul de ũ2*
# return     : float dans [0, 1], mesure de polarisation φ_dH(p)
def ph_dh_approbations(p, nb_relance):
    # Vérification que le profil n'est pas vide
    if not p:
        raise ValueError("Le profil p ne peut pas être vide.")
    # Vérification que nb_relance est un entier strictement positif
    if not isinstance(nb_relance, int) or nb_relance <= 0:
        raise ValueError("nb_relance doit être un entier strictement positif.")
    # Vérification que tous les bulletins ont la même longueur
    m = len(p[0])
    if any(len(a) != m for a in p):
        raise ValueError("Tous les bulletins doivent avoir le même nombre de candidates.")
    # Vérification que les bulletins ne contiennent que des 0 et des 1
    if any(v not in (0, 1) for a in p for v in a):
        raise ValueError("Les bulletins d'approbation ne doivent contenir que des 0 ou des 1.")

    n = len(p)   # nombre de votantes
    m = len(p[0])  # nombre de candidates

    u1 = u1_approbations(p)              # coût du consensus global (1 centroïde)
    u2 = u2_approbations(p, nb_relance)  # coût des deux consensus par cluster (2 centroïdes)

    # φ_dH(p) = (2 / (n × m)) × (u1*(p) - ũ2*(p))
    return max(0, (2 / (n * m)) * (u1 - u2))  # max(0, ...) pour éviter les valeurs négatives dues au k-means


# Calcule la mesure de polarisation φ_dS pour un profil de votes par ordres totaux.
# φ_dS mesure l'écart entre le coût d'un consensus global (u1*)
# et le coût de deux consensus par cluster (ũ2*).
# Une valeur élevée indique une forte polarisation.
# Formule : φ_dS(p) = (4 / (n × m²)) × (u1*(p) - ũ2*(p))
# p          : liste de n bulletins d'ordres totaux (permutations de 1 à m)
# nb_relance : int, nombre de relances du k-means pour le calcul de ũ2*
# return     : float dans [0, 1], mesure de polarisation φ_dS(p)
def ph_ds_ordres(p, nb_relance):
    # Vérification que le profil n'est pas vide
    if not p:
        raise ValueError("Le profil p ne peut pas être vide.")
    # Vérification que nb_relance est un entier strictement positif
    if not isinstance(nb_relance, int) or nb_relance <= 0:
        raise ValueError("nb_relance doit être un entier strictement positif.")
    # Vérification que chaque bulletin est une permutation valide de 1 à m
    m = len(p[0])
    for a in p:
        if sorted(a) != list(range(1, m + 1)):
            raise ValueError(
                f"Chaque bulletin doit être une permutation de 1 à {m}. Bulletin invalide : {a}"
            )

    n = len(p)     # nombre de votantes
    m = len(p[0])  # nombre de candidates

    _, u1 = u1_ordres(p)              # coût du consensus global (on ignore le bulletin)
    u2 = u2_ordres(p, nb_relance)     # coût des deux consensus par cluster

    # φ_dS(p) = (4 / (n × m²)) × (u1*(p) - ũ2*(p))
    return max(0, (4 / (n * m**2)) * (u1 - u2))  # max(0, ...) pour éviter les valeurs négatives dues au k-means

