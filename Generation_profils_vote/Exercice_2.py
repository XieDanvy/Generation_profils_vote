import random

#La méthode génère un profil de votes par classement par ordres totaux
#n: nombre de votantes
#m: nombre de candidates
#polarisation: float compris entre 0 (tout le monde à le même vote) et 1 (société divisée en deux moitiés opposées)

def profil_ordres_totaux(n, m, polarisation):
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
    
    #Création du classement de base
    vote_base=[i for i in range(1,m+1)]
    
    #On mélange ce classement pour obtenir un classement aléatoire
    random.shuffle(vote_base)
    
    #Création du classement opposé
    vote_oppose=vote_base[::-1]
    
    #Calcul de la répartition des votantes selon le niveau de polarisation
    nb_vote_oppose=int((n/2)*polarisation)
    nb_vote_base=n-nb_vote_oppose
    
    #Création de l'urne
    profil=[]
    
    #On ajoute les bulletins de base
    for i in range(nb_vote_base):
        profil.append(list(vote_base))
        
    #On ajoute les bulletins opposés
    for k in range(nb_vote_oppose):
        profil.append(list(vote_oppose))
        
    #On mélange les bulletins pour ne pas créer deux bloques homogènes
    random.shuffle(profil)
    
    return profil


