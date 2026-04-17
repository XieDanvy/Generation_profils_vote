import matplotlib.pyplot as plt
from Exercice_1 import profil_approbation
from Exercice_2 import profil_ordres_totaux
from Exercice_3 import distances_approbation, distances_ordres_totaux
from Exercice_5 import phi2_approbation, phi2_ordres_totaux


#Trace l'évolution de la mesure de polarisation de phi^2 en fonction du niveau de polarisation utilisé
#n: nombre de votantes
#m: nombre de candidates
#pas: l'écart entre chaque niveau de polarisation testé
#repetitions: nombre de simulations par niveau pour faire une moyenne afin de limiter les valeurs abérrantes

def evolution_phi2(n, m, pas, repetitions):
    # Vérification des types
    if not isinstance(n, int) or not isinstance(m, int):
        raise TypeError("n et m doivent être des entiers.")
    if not isinstance(pas, (int, float)):
        raise TypeError("pas doit être un nombre.")
    if not isinstance(repetitions, int):
        raise TypeError("repetitions doit être un entier.")

    # Vérification que n et m sont strictement positifs et pairs
    if n <= 0 or m <= 0:
        raise ValueError("n et m doivent être strictement positifs.")
    if n % 2 != 0 or m % 2 != 0:
        raise ValueError("n et m doivent être pairs.")

    # Vérification que pas est strictement positif pour éviter une boucle infinie
    if pas <= 0:
        raise ValueError("pas doit être strictement positif.")

    # Vérification que repetitions est strictement positif pour éviter une division par zéro
    if repetitions <= 0:
        raise ValueError("repetitions doit être strictement positif.")
    
    #Création des niveaux de polarisation, qui sera l'axe des abscisses
    niveaux=[]
    i=0.0
    
    # On génère les paliers de 0.0 jusqu'à 1.0
    while i<=1.0:
        niveaux.append(i)
        i+=pas
        
    #Listes pour stocker les résultats, qui représenteront l'axe des ordonnées
    phi_approx=[]
    phi_ordre=[]
    
    for p in niveaux:
        #Test pour les votes par approbation
        val_approx=0
        
        #On répète l'expérience plusieurs fois pour éviter les valeurs extrêmes
        for i in range(repetitions):
            profil=profil_approbation(n, m, p)
            val_approx+=phi2_approbation(profil)
            
        #On calcule la moyenne de ces tirages et on la stocke
        phi_approx.append(val_approx/repetitions)
        
        #Test pour les votes par ordres totaux
        val_ordre=0
        for j in range(repetitions):
            profil=profil_ordres_totaux(n, m, p)
            val_ordre+=phi2_ordres_totaux(profil)
        #On calcule la moyenne de ces tirages et on la stocke
        phi_ordre.append(val_ordre/repetitions)
    
    #Lancement du graphique avec Matplotlib
    plt.figure(figsize=(10, 5))
    
    # Tracé des deux courbes avec des styles différents pour les distinguer
    plt.plot(niveaux, phi_approx, label='Votes par approbation', marker='o', linestyle='-', color='b')
    plt.plot(niveaux, phi_ordre, label='Votes par ordre total', marker='s', linestyle='--', color='r')
    
    #Titres, légendes, grille
    plt.xlabel('Niveau de polarisation')
    plt.ylabel('Phi^2(p)')
    plt.title('Évolution de la mesure de polarisation')
    plt.legend()
    plt.grid(True)
    
    #Affichage du graphique
    plt.show()

#Exemple
evolution_phi2(20, 6, 0.05, 10)