# Tri de pièces avec un cobot Niryo

Le bras repère des pièces par caméra et les range selon leur forme et leur couleur.

Projet de robotique, ESEO, 2026.

![La cellule réelle](images/robot.jpg)

## Fonctionnement

1. Le bras se place au-dessus de la zone filmée.
2. Il cherche chaque type de pièce connu, le prend et le dépose à la position enregistrée.
3. Il s’arrête après deux passages complets sans pièce connue.

La version actuelle range les cercles rouges, les carrés rouges et les cercles bleus. Les autres pièces s’ajoutent dans le tableau `DEPOTS` de `tri_couleur.py`.

## Contenu

| Fichier | Rôle |
|---|---|
| `tri_couleur.py` | Cycle de tri |
| `enregistrer_pose.py` | Enregistre la position actuelle du bras sous un nom |
| `pieces_3d/` | Boîte de rangement, couvercle et pièces, en SolidWorks et en STL |

Le programme du convoyeur et du second bras n’est pas dans ce dépôt.

## Lancer le projet

Il faut un Niryo Ned2 avec Vision Set, un espace de travail nommé `cam view` et une position `cam2`, créés dans Niryo Studio.

```
pip install pyniryo
python enregistrer_pose.py cercR
python tri_couleur.py --une
python tri_couleur.py
```

`--une` trie une seule pièce, pour un premier essai. L’adresse du robot se règle dans `ROBOT_IP` et dans `enregistrer_pose.py`.

## Portfolio

Maquette 3D et autres projets : [portfolio de Maram Sallami](https://maram21163.github.io/maram-sallami-portfolio/#tri)
