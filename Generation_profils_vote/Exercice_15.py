import numpy as np
import matplotlib.pyplot as plt
from matplotlib.widgets import Slider
from Exercice_1 import profil_approbation
from Exercice_2 import profil_ordres_totaux
from Exercice_14 import ph_dh_approbations, ph_ds_ordres


# Trace l'évolution des mesures de polarisation φ_dH et φ_dS
# en fonction du niveau de polarisation des profils générés.
# Deux sliders permettent de contrôler dynamiquement :
#   - nb_niveaux     : le nombre de points sur l'axe X (résolution de la courbe)
#   - nb_repetitions : le nombre de profils générés par niveau (stabilité de la courbe)
# n          : int pair, nombre de votantes dans chaque profil généré
# m          : int pair, nombre de candidates dans chaque profil généré
# nb_relances: int, nombre de relances du k-means pour le calcul de ũ2*
# return     : None, affiche le graphique interactif
def plot_q15(n=10, m=4, nb_relances=5):
    # Vérification des types
    if not isinstance(n, int) or not isinstance(m, int):
        raise TypeError("n et m doivent être des entiers.")
    if not isinstance(nb_relances, int):
        raise TypeError("nb_relances doit être un entier.")
    # Vérification que n et m sont strictement positifs et pairs
    if n <= 0 or m <= 0:
        raise ValueError("n et m doivent être strictement positifs.")
    if n % 2 != 0 or m % 2 != 0:
        raise ValueError("n et m doivent être pairs.")
    # Vérification que nb_relances est strictement positif
    if nb_relances <= 0:
        raise ValueError("nb_relances doit être strictement positif.")

    fig, axes = plt.subplots(1, 2, figsize=(13, 6))
    plt.subplots_adjust(bottom=0.3)  # espace réservé en bas pour les sliders

    # Slider pour le nombre de niveaux de polarisation testés (résolution de l'axe X)
    ax_slider_niveaux = plt.axes([0.2, 0.13, 0.6, 0.03])
    slider_niveaux = Slider(
        ax=ax_slider_niveaux,
        label='nb_niveaux',
        valmin=3,
        valmax=30,
        valinit=10,
        valstep=1
    )

    # Slider pour le nombre de profils générés par niveau (stabilité de la courbe)
    ax_slider_rep = plt.axes([0.2, 0.07, 0.6, 0.03])
    slider_rep = Slider(
        ax=ax_slider_rep,
        label='nb_repetitions',
        valmin=1,
        valmax=30,
        valinit=10,
        valstep=1
    )

    # Recalcule et redessine les graphiques à chaque mouvement de slider
    # val : valeur du slider (non utilisée directement, on lit slider.val)
    def update(val):
        nb_niveaux     = int(slider_niveaux.val)  # nombre de points sur l'axe X
        nb_repetitions = int(slider_rep.val)       # nombre de répétitions par niveau

        # Niveaux de polarisation uniformément répartis entre 0 et 1
        niveaux = np.linspace(0, 1, nb_niveaux)

        # Listes pour stocker moyenne et écart-type de φ_dH et φ_dS par niveau
        moy_dH, std_dH = [], []
        moy_dS, std_dS = [], []

        for pol in niveaux:
            # Calcul de φ_dH sur nb_repetitions profils par approbations
            vals_dH = [
                ph_dh_approbations(profil_approbation(n, m, pol), nb_relances)
                for _ in range(nb_repetitions)
            ]
            moy_dH.append(np.mean(vals_dH))  # moyenne de φ_dH pour ce niveau
            std_dH.append(np.std(vals_dH))   # écart-type de φ_dH pour ce niveau

            # Calcul de φ_dS sur nb_repetitions profils par ordres totaux
            vals_dS = [
                ph_ds_ordres(profil_ordres_totaux(n, m, pol), nb_relances)
                for _ in range(nb_repetitions)
            ]
            moy_dS.append(np.mean(vals_dS))  # moyenne de φ_dS pour ce niveau
            std_dS.append(np.std(vals_dS))   # écart-type de φ_dS pour ce niveau

        # Conversion en tableaux numpy pour les opérations vectorielles
        moy_dH = np.array(moy_dH)
        std_dH = np.array(std_dH)
        moy_dS = np.array(moy_dS)
        std_dS = np.array(std_dS)

        # Nettoyage des axes avant de redessiner
        for ax in axes:
            ax.cla()

        # Graphique gauche : φ_dH (votes par approbations)
        axes[0].plot(niveaux, moy_dH, color='steelblue', linewidth=2, label='φ_dH moyen')
        axes[0].fill_between(
            niveaux, moy_dH - std_dH, moy_dH + std_dH,
            alpha=0.25, color='steelblue', label='±1 écart-type'  # zone de confiance
        )
        axes[0].set_title('Votes par approbations')
        axes[0].set_xlabel('Niveau de polarisation')
        axes[0].set_ylabel('φ_dH(p)')
        axes[0].set_xlim(0, 1)
        axes[0].set_ylim(0, 1.05)  # légèrement au-dessus de 1 pour la lisibilité
        axes[0].legend()
        axes[0].grid(True, alpha=0.3)

        # Graphique droit : φ_dS (votes par ordres totaux)
        axes[1].plot(niveaux, moy_dS, color='darkorange', linewidth=2, label='φ_dS moyen')
        axes[1].fill_between(
            niveaux, moy_dS - std_dS, moy_dS + std_dS,
            alpha=0.25, color='darkorange', label='±1 écart-type'  # zone de confiance
        )
        axes[1].set_title('Votes par ordres totaux')
        axes[1].set_xlabel('Niveau de polarisation')
        axes[1].set_ylabel('φ_dS(p)')
        axes[1].set_xlim(0, 1)
        axes[1].set_ylim(0, 1.05)  # légèrement au-dessus de 1 pour la lisibilité
        axes[1].legend()
        axes[1].grid(True, alpha=0.3)

        fig.suptitle(f'Évolution de φ_dH et φ_dS (n={n}, m={m})', fontsize=13)
        fig.canvas.draw_idle()  # redessine sans bloquer l'interface

    # Premier tracé au lancement avec les valeurs initiales des sliders
    update(None)

    # Connexion des sliders à la fonction update (appelée à chaque changement)
    slider_niveaux.on_changed(update)
    slider_rep.on_changed(update)

    plt.show()


if __name__ == '__main__':
    # Point d'entrée : n=10 votantes, m=4 candidates, 5 relances k-means
    plot_q15(n=10, m=4, nb_relances=5)

