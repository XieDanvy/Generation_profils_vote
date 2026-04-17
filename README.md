# Projet – Analyse de la Polarisation
### L3 Informatique – Fondements Mathématiques pour l'Aide à la Décision – 2025-2026

## Description

Ce projet étudie la polarisation des préférences exprimées lors de processus électoraux.
Il implémente et compare plusieurs mesures de polarisation sur deux types de votes :
les votes par approbations et les votes par ordres totaux.

---

## Prérequis

- Python 3.x
- Les bibliothèques suivantes :


```bash
pip install numpy scipy matplotlib
```

---

## Structure des fichiers

| Fichier | Description |
|---|---|
| `Exercice_1.py` | Génération aléatoire de profils par approbations |
| `Exercice_2.py` | Génération aléatoire de profils par ordres totaux |
| `Exercice_3.py` | Calcul des distances $d_{kl}$ pour les approbations et les ordres totaux |
| `Exercice_5.py` | Calcul de la mesure $\phi^2$ pour les approbations et les ordres totaux |
| `Exercice_6.py` | Tracé de l'évolution de $\phi^2$ (Question 6) |
| `Exercice_8.py` | Calcul de la distance de Hamming et de la distance de Spearman |
| `Exercice_12.py` | Calcul de $u_1^*(p)$ pour les approbations et les ordres totaux |
| `Exercice_13.py` | Calcul de $\tilde{u}_2^*(p)$ via k-means pour les deux types de votes |
| `Exercice_14.py` | Calcul de $\phi_{d_H}$ et $\phi_{d_S}$ |
| `Exercice_15.py` | Tracé de l'évolution de $\phi_{d_H}$ et $\phi_{d_S}$ (Question 15) |

---

## Lancer le code

Ouvrir un terminal dans le dossier du projet, puis lancer le fichier souhaité :

```bash
python Exercice_1.py       # test de la génération de profils par approbations
python Exercice_2.py       # test de la génération de profils par ordres totaux
python Exercice_6.py       # affiche le graphique de phi^2
python Exercice_15.py      # affiche le graphique de phi_dH et phi_dS
```

> **Note** : le fichier `Exercice_15.py` ouvre une fenêtre
> graphique interactive avec des sliders pour contrôler les paramètres.

---

## Lancer les tests

```bash
pytest Exercice_1_test.py -v
pytest Exercice_2_test.py -v
```

---

## Auteurs

- Danvy XIE
- Akash NADARAJAH

