"""
Module de prédiction des chiffres à l'aide du modèle CNN.
"""

import numpy as np
import tensorflow as tf
import os
import sys

# Ajouter le répertoire parent au path pour les imports
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from services.preprocessing import preprocess_image_from_array


class DigitPredictor:
    """Classe pour gérer les prédictions de chiffres avec le modèle CNN."""
    
    def __init__(self, model_path='model/cnn_model.h5'):
        """
        Initialise le prédicteur avec le modèle CNN.
        
        Args:
            model_path: Chemin vers le fichier du modèle .h5
        """
        self.model = None
        self.model_path = model_path
        self._load_model()
    
    def _load_model(self):
        """Charge le modèle CNN depuis le fichier."""
        try:
            if os.path.exists(self.model_path):
                self.model = tf.keras.models.load_model(self.model_path)
                print(f"Modèle chargé depuis {self.model_path}")
            else:
                print(f"⚠️  Modèle non trouvé à {self.model_path}")
                print("Création d'un modèle placeholder pour le développement...")
                self._create_placeholder_model()
        except Exception as e:
            print(f"Erreur lors du chargement du modèle: {e}")
            print("Création d'un modèle placeholder...")
            self._create_placeholder_model()
    
    def _create_placeholder_model(self):
        """Crée un modèle placeholder simple pour le développement."""
        from tensorflow.keras import layers, models
        
        # Modèle simple pour développement/test
        self.model = models.Sequential([
            layers.Input(shape=(32, 20, 1)),
            layers.Conv2D(32, (3, 3), activation='relu'),
            layers.MaxPooling2D((2, 2)),
            layers.Conv2D(64, (3, 3), activation='relu'),
            layers.MaxPooling2D((2, 2)),
            layers.Flatten(),
            layers.Dense(128, activation='relu'),
            layers.Dropout(0.5),
            layers.Dense(10, activation='softmax')  # 10 classes (0-9)
        ])
        
        # Compiler avec des poids aléatoires (non entraîné)
        self.model.compile(
            optimizer='adam',
            loss='sparse_categorical_crossentropy',
            metrics=['accuracy']
        )
        
        print("⚠️  Modèle placeholder créé. Remplacez-le par votre modèle entraîné.")
    
    def predict_digit(self, digit_image):
        """
        Prédit un chiffre depuis une image.
        
        Args:
            digit_image: Tableau numpy de l'image du chiffre (grayscale)
        
        Returns:
            Tuple (chiffre_prédit, confiance)
        """
        if self.model is None:
            return 0, 0.0
        
        # Prétraiter l'image
        processed = preprocess_image_from_array(digit_image)
        
        # Prédiction
        predictions = self.model.predict(processed, verbose=0)
        digit = np.argmax(predictions[0])
        confidence = float(predictions[0][digit])
        
        return int(digit), confidence
    
    def predict_digits(self, digit_images):
        """
        Prédit plusieurs chiffres depuis une liste d'images.
        
        Args:
            digit_images: Liste de tableaux numpy d'images de chiffres
        
        Returns:
            Liste de tuples (chiffre, confiance) pour chaque image
        """
        predictions = []
        for digit_img in digit_images:
            digit, confidence = self.predict_digit(digit_img)
            predictions.append((digit, confidence))
        return predictions
    
    def predict_meter_value(self, digit_images):
        """
        Prédit la valeur complète du compteur depuis les images de chiffres.
        
        Args:
            digit_images: Liste de 8 images de chiffres
        
        Returns:
            String représentant la valeur du compteur (ex: "01234567")
        """
        predictions = self.predict_digits(digit_images)
        value = ''.join([str(digit) for digit, _ in predictions])
        return value
