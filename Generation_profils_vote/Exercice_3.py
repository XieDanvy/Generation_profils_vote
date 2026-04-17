#Calcule l'ensemble des distances diff_kl pour un profil de votes par approbation
#profil: L'urne contenant les bulletins de 0 et de 1

def distances_approbation(profil):

    # Si l'urne est vide, on renvoie un dictionnaire vide
    if not profil:
        return {}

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
    

    distances={}
    
    # Récupération du nombre de candidates
    m=len(profil[0])
    
    #Parcours de toutes les paires de candidates possibles
    for k in range(m):
        
        #On commence 'l' à 'k+1' pour ne pas comparer une candidate avec elle-même, et pour ne pas calculer (1, 0) si on a déjà fait (0, 1)
        for l in range(k+1, m):
            
            #Initialisation des compteurs pour la comparaison entre la candidate k et l
            compt_kl=0
            compt_lk=0
            
            for bulletin in profil:
                # Si la votante préfère k à l
                if bulletin[k]==1 and bulletin[l]==0:
                    compt_kl+=1
                    
                # Si la votante préfère l à k
                elif bulletin[l]==1 and bulletin[k]==0:
                    compt_lk+=1
                    
            #Calcul de la distance mathématique finale entre k et l
            diff_kl=abs(compt_kl-compt_lk)
            
            #On stocke le résultat dans le dictionnaire avec le tuple (k, l) comme clé
            distances[(k, l)]=diff_kl
            
    return distances



