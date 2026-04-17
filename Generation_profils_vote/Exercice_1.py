import random

#La méthode génère un profil de votes par approbation
#n: nombre de votantes
#m: nombre de candidates
#polarisation: float compris entre 0 (tout le monde à le même vote) et 1 (société divisée en deux moitiés opposées)


def profil_approbation(n, m, polarisation):
    # Vérification des types
    if not isinstance(n, int) or not isinstance(m, int):
        raise TypeError("n et m doivent être des entiers.")
    if not isinstance(polarisation, (int, float)):
        raise TypeError("polarisation doit être un nombre.")
    # Vérification que n et m sont strictement positifs
    if n <= 0 or m <= 0:
        raise ValueError("n et m doivent être strictement positifs.")
    #On vérifie la validité des paramètres
    if n%2!=0 or m%2!=0:
        raise ValueError("n et m doivent être pairs")
    if not (0<=polarisation<=1):
        raise ValueError("La polarisation doit être comprise entre 0 et 1")
    
    #Création du bulletin de référence
    a=[]
    for i in range(m):
        a.append(random.randint(0, 1))
        
    #Création du bulletin opposé, on inverse les 0 et 1
    a_barre=[1-j for j in a]
    
    #Calcul de la répartition des votantes selon le niveau de polarisation
    nb_a_barre=int((n/2)*polarisation)
    nb_a=n-nb_a_barre
    
    #Création de l'urne
    profil=[]
    
    #On ajoute les bulletins de base
    for i in range(nb_a):
        profil.append(list(a))
        
    #On ajoute les bulletins opposés
    for j in range(nb_a_barre):
        profil.append(list(a_barre))
    #On mélange les bulletins pour ne pas créer deux bloques homogènes
    random.shuffle(profil)
    
    return profil

