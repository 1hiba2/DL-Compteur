"""
Configuration des zones de découpe des chiffres pour chaque type de compteur.
Chaque tuple représente (x, y, width, height) pour une bounding box.
"""

digit_borders_T1 = [
    (253, 82, 24, 36),
    (281, 82, 24, 38),
    (308, 82, 18, 36),
    (336, 81, 23, 40),
    (362, 82, 19, 32),
    (389, 83, 25, 38),
    (417, 83, 23, 36),
    (446, 82, 30, 40)
]

digit_borders_T2 = [
    (248, 99, 28, 53),
    (297, 98, 29, 53),
    (347, 98, 32, 50),
    (396, 94, 33, 55),
    (447, 93, 31, 55),
    (497, 93, 33, 53),
    (546, 92, 34, 53),
    (596, 86, 36, 58)
]

digit_borders_T3 = [
    (99, 280, 20, 29),
    (127, 280, 20, 28),
    (156, 280, 20, 28),
    (181, 279, 22, 29),
    (212, 280, 20, 25),
    (240, 277, 17, 32),
    (264, 276, 20, 31),
    (286, 270, 20, 40)
]

digit_borders_T4 = [
    (4, 39, 27, 42),
    (40, 33, 25, 40),
    (75, 30, 28, 41),
    (113, 23, 26, 42),
    (147, 21, 24, 36),
    (188, 13, 21, 38),
    (219, 6, 24, 40),
    (251, 5, 28, 38)
]

# Dictionnaire pour accès facile par type de compteur
DIGIT_BORDERS = {
    'T1': digit_borders_T1,
    'T2': digit_borders_T2,
    'T3': digit_borders_T3,
    'T4': digit_borders_T4
}
