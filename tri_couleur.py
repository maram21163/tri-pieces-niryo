"""
Tri de pièces par couleur (et forme) avec le Niryo Ned2 + Vision Set.

Le bras va à "cam2" (au-dessus du workspace "cam view"), cherche chaque type de
pièce configuré dans DEPOTS, la prend avec vision_pick, la dépose sur sa pose
sauvegardée, et recommence jusqu'à ce que plus aucune pièce connue ne soit vue.

Seules les pièces qui ont une pose de dépôt dans DEPOTS sont prises : pour trier
une nouvelle pièce, sauvegardez sa pose dans Niryo Studio et ajoutez une ligne.

Lancer :  python tri_couleur.py
"""

from pyniryo import NiryoRobot, ObjectColor, ObjectShape

# ---------------------------------------------------------------- CONFIG
ROBOT_IP = "192.168.1.1"
WORKSPACE = "cam view"
POSE_OBSERVATION = "cam2"
HEIGHT_OFFSET = 0.0            # en mètres ; 0.005 si la pince touche la table
MAX_TOURS_VIDES = 2            # tours complets sans rien trouver avant d'arrêter

# (forme, couleur) -> nom de la pose de dépôt sauvegardée dans Niryo Studio
DEPOTS = {
    ("CIRCLE", "RED"): "cercR",
    ("SQUARE", "RED"): "carre red",
    ("CIRCLE", "BLUE"): "cer bl",
    # À créer dans Niryo Studio puis décommenter :
    # ("SQUARE", "BLUE"): "carreB",
    # ("CIRCLE", "GREEN"): "cercV",
    # ("SQUARE", "GREEN"): "carreV",
}
# -----------------------------------------------------------------------


def vision_pick(robot, forme, couleur):
    """True si une pièce de ce type a été prise.
    pyniryo lève KeyError quand rien n'est trouvé (forme/couleur vides)."""
    try:
        trouve, _, _ = robot.vision_pick(
            WORKSPACE,
            height_offset=HEIGHT_OFFSET,
            shape=ObjectShape[forme],
            color=ObjectColor[couleur],
        )
        # selon la version, pyniryo renvoie False ou la chaîne 'False'
        return str(trouve).strip().lower() == "true"
    except KeyError:
        return False


def main():
    import sys
    une_seule = "--une" in sys.argv   # python tri_couleur.py --une : 1 pièce puis stop
    robot = NiryoRobot(ROBOT_IP)
    try:
        robot.calibrate_auto()
        robot.update_tool()

        disponibles = set(robot.get_saved_pose_list())
        for cible in DEPOTS.values():
            if cible not in disponibles:
                raise SystemExit(f"Pose '{cible}' introuvable sur le robot.")

        pose_obs = robot.get_pose_saved(POSE_OBSERVATION)
        compteur = {}
        tours_vides = 0

        while tours_vides < MAX_TOURS_VIDES:
            pris_ce_tour = 0
            for (forme, couleur), cible in DEPOTS.items():
                robot.move_pose(pose_obs)
                robot.release_with_tool()
                if not vision_pick(robot, forme, couleur):
                    continue
                print(f"Pris : {forme} {couleur} -> {cible}")
                robot.move_pose(robot.get_pose_saved(cible))
                robot.release_with_tool()
                compteur[cible] = compteur.get(cible, 0) + 1
                pris_ce_tour += 1
                if une_seule:
                    break
            if une_seule:
                break
            tours_vides = 0 if pris_ce_tour else tours_vides + 1

        robot.move_pose(pose_obs)
        print("Tri terminé :", compteur or "aucune pièce trouvée")
    finally:
        robot.close_connection()


if __name__ == "__main__":
    main()
