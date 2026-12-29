"""
Enregistre la position actuelle du bras sous un nom, puis ouvre la pince.

Usage :  python enregistrer_pose.py tri_cercR
(placer d'abord le bras à la main avec le bouton Free Motion)
"""
import sys
from pyniryo import NiryoRobot

nom = sys.argv[1]
robot = NiryoRobot("192.168.1.1")
try:
    pose = robot.get_pose()
    robot.save_pose(nom, pose)
    print(f"Pose '{nom}' enregistrée :", [round(v, 3) for v in pose.to_list()])
    robot.release_with_tool()
finally:
    robot.close_connection()
