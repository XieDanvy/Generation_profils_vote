from Exercice_3 import distances_approbation, distances_ordres_totaux

#Calcule la mesure de polarisation phi^2 pour un profil de votes par approbation
#profil: L'urne contenant les bulletins

def phi2_approbation(profil):
    #Si l'urne est vide, la polarisation est de 0
    if not profil:
        return 0

    # Vérification que profil est bien une liste
    if not isinstance(profil, list):
        raise TypeError("Le profil doit être une liste de bulletins.")

    # Vérification que les bulletins ne sont pas vides
    m = len(profil[0])
    if m == 0:
        raise ValueError("Les bulletins ne peuvent pas être vides.")

    # Vérification que tous les bulletins ont la même longueur
    if any(len(b) != m for b in profil):
        raise ValueError("Tous les bulletins doivent avoir le même nombre de candidates.")

    # Vérification que les bulletins ne contiennent que des 0 et des 1
    if any(v not in (0, 1) for b in profil for v in b):
        raise ValueError("Les bulletins d'approbation ne doivent contenir que des 0 ou des 1.")
    
    #On récupère le nombre de votantes n et de candidates m
    n=len(profil)
    m=len(profil[0])
    
    #S'il y a moins de 2 candidates, on ne peut pas faire de paires
    if m<2:
        return 0
    
    #Définition du dénominateur de la formule mathématique
    nb_paires=(m*(m-1))//2
    denominateur=n*nb_paires
    
    #Récupération des distances calculées à la question 3
    distances=distances_approbation(profil)
    polarisation_phi2=0
    
    #Application de la somme mathématique
    for diff_kl in distances.values():
        polarisation_phi2+=(n-diff_kl)/denominateur
    
    #Retourne la valeur de la polarisation compris entre 0 et 1
    return polarisation_phi2

#Calcule la mesure de polarisation phi^2 pour un profil de votes par ordres totaux
#profil: L'urne contenant les bulletins

def phi2_ordres_totaux(profil):
     # Si l'urne est vide, la polarisation est de 0
    if not profil:
        return 0

    # Vérification que profil est bien une liste
    if not isinstance(profil, list):
        raise TypeError("Le profil doit être une liste de bulletins.")

    # Vérification que les bulletins ne sont pas vides
    m = len(profil[0])
    if m == 0:
        raise ValueError("Les bulletins ne peuvent pas être vides.")

    # Vérification que tous les bulletins ont la même longueur
    if any(len(b) != m for b in profil):
        raise ValueError("Tous les bulletins doivent avoir le même nombre de candidates.")

    # Vérification que chaque bulletin est une permutation valide de 1 à m
    for b in profil:
        if sorted(b) != list(range(1, m + 1)):
            raise ValueError(
                f"Chaque bulletin doit être une permutation de 1 à {m}. Bulletin invalide : {b}"
            )
    
    #On récupère le nombre de votantes n et de candidates m
    n=len(profil)
    m=len(profil[0])
    
    #S'il y a moins de 2 candidates, on ne peut pas faire de paires
    if m<2:
        return 0 
    
    #Définition du dénominateur de la formule mathématique
    nb_paires=(m*(m-1))//2
    denominateur=n*nb_paires
    
    #Récupération des distances calculées à la question 3
    distances=distances_ordres_totaux(profil)
    polarisation_phi2=0
    
    #Application de la somme mathématique
    for diff_kl in distances.values():
        polarisation_phi2+=(n-diff_kl)/denominateur
        
    #Retourne la valeur de la polarisation compris entre 0 et 1
    return polarisation_phi2

