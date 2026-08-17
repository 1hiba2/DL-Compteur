"""
Module d'extraction des chiffres depuis une frame vidéo.
Utilise les bounding boxes définies pour chaque type de compteur.
"""

import cv2
import numpy as np
import sys
import os

# Ajouter le répertoire parent au path pour les imports
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from config.digit_borders import DIGIT_BORDERS


def extract_digits(frame, meter_type):
    """
    Extrait les zones de chiffres depuis une frame selon le type de compteur.
    
    Args:
        frame: Frame OpenCV (BGR)
        meter_type: Type de compteur ('T1', 'T2', 'T3', 'T4')
    
    Returns:
        Liste de tableaux numpy représentant chaque chiffre extrait
    """
    if meter_type not in DIGIT_BORDERS:
        raise ValueError(f"Type de compteur invalide: {meter_type}")
    
    borders = DIGIT_BORDERS[meter_type]
    digits = []
    
    # Convertir en grayscale
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    
    for x, y, w, h in borders:
        # Extraire la région du chiffre
        digit_roi = gray[y:y+h, x:x+w]
        
        # S'assurer que la région est valide
        if digit_roi.size > 0:
            digits.append(digit_roi)
        else:
            # Si la région est invalide, créer une image vide
            digits.append(np.zeros((h, w), dtype=np.uint8))
    
    return digits


def draw_bounding_boxes(frame, meter_type):
    """
    Dessine les bounding boxes sur la frame pour visualisation.
    
    Args:
        frame: Frame OpenCV (BGR)
        meter_type: Type de compteur ('T1', 'T2', 'T3', 'T4')
    
    Returns:
        Frame avec bounding boxes dessinées
    """
    if meter_type not in DIGIT_BORDERS:
        return frame
    
    borders = DIGIT_BORDERS[meter_type]
    frame_copy = frame.copy()
    
    for x, y, w, h in borders:
        # Dessiner un rectangle vert
        cv2.rectangle(frame_copy, (x, y), (x + w, y + h), (0, 255, 0), 2)
    
    return frame_copy
