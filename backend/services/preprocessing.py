"""
Module de prétraitement des images de chiffres.
Fonction exacte requise pour le prétraitement avant prédiction.
"""

import numpy as np
from PIL import Image


def preprocess_image_from_array(image_array, img_height=32, img_width=20):
    """
    Prétraite une image de chiffre pour la prédiction CNN.
    
    Args:
        image_array: Tableau numpy représentant l'image (grayscale)
        img_height: Hauteur de sortie (défaut: 32)
        img_width: Largeur de sortie (défaut: 20)
    
    Returns:
        Tableau numpy prétraité avec shape (1, height, width, 1)
    """
    img = Image.fromarray(image_array).convert("L")
    img = img.resize((img_width, img_height))
    img_array = np.array(img, dtype=np.float32) / 255.0
    img_array = np.expand_dims(img_array, axis=-1)
    img_array = np.expand_dims(img_array, axis=0)
    return img_array
