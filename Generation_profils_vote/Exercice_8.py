#Calcule la distance de Hamming entre deux bulletins de votes par approbation
#bulletin1, bulletin2: listes de 0 et de 1 représentant les choix des votantes

def distance_hamming(bulletin1, bulletin2):
    # Vérification que les deux bulletins sont bien des listes
    if not isinstance(bulletin1, list) or not isinstance(bulletin2, list):
        raise TypeError("Les bulletins doivent être des listes.")

    # Vérification que les bulletins ne sont pas vides
    if len(bulletin1) == 0 or len(bulletin2) == 0:
        raise ValueError("Les bulletins ne peuvent pas être vides.")

    # Vérification que les deux bulletins ont la même longueur
    if len(bulletin1) != len(bulletin2):
        raise ValueError("Les bulletins doivent avoir la même longueur.")

    # Vérification que les bulletins ne contiennent que des 0 et des 1
    if any(v not in (0, 1) for v in bulletin1 + bulletin2):
        raise ValueError("Les bulletins ne doivent contenir que des 0 ou des 1.")
    
    distance=0
    
    #Récupération du nombre total de candidats
    m=len(bulletin1)
    
    #Parcours de chaque candidat
    for i in range(m):
        #Si les deux votantes ont un avis différent sur la candidate 'i', on ajoute 1 à la distance
        if bulletin1[i]!=bulletin2[i]:
            distance+=1
            
    return distance


#Calcule la distance de Hamming entre deux bulletins de votes par ordres totaux
#bulletin1, bulletin2: listes de 0 et de 1 représentant les choix des votantes

def distance_spearman(bulletin1, bulletin2):
    # Vérification que les deux bulletins sont bien des listes
    if not isinstance(bulletin1, list) or not isinstance(bulletin2, list):
        raise TypeError("Les bulletins doivent être des listes.")

    # Vérification que les bulletins ne sont pas vides
    if len(bulletin1) == 0 or len(bulletin2) == 0:
        raise ValueError("Les bulletins ne peuvent pas être vides.")

    # Vérification que les deux bulletins ont la même longueur
    if len(bulletin1) != len(bulletin2):
        raise ValueError("Les bulletins doivent avoir la même longueur.")

    m = len(bulletin1)  # nombre de candidates

    # Vérification que chaque bulletin est une permutation valide de 1 à m
    if sorted(bulletin1) != list(range(1, m + 1)):
        raise ValueError(f"bulletin1 doit être une permutation de 1 à {m}. Reçu : {bulletin1}")
    if sorted(bulletin2) != list(range(1, m + 1)):
        raise ValueError(f"bulletin2 doit être une permutation de 1 à {m}. Reçu : {bulletin2}")
    
    distance=0
    # Récupération du nombre total de candidates
    m=len(bulletin1)
    
    #Parcours de chaque candidate
    for candidat in range(m):
        
        #Recherche du rang de la candidate dans chaque bulletin
        rang1=bulletin1[candidat]
        rang2=bulletin2[candidat]
        
        #Calcul de l'écart pour cette candidate
        distance+=abs(rang1-rang2)
        
    return distance

