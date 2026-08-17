"""
Module de traitement vidéo en temps réel.
Gère la lecture vidéo, l'extraction des chiffres et les prédictions.
"""

import cv2
import time
import sys
import os
from datetime import datetime
from typing import List, Dict, Optional

# Ajouter le répertoire parent au path pour les imports
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from services.digit_extractor import extract_digits, draw_bounding_boxes
from services.predictor import DigitPredictor
from services.logic_validator import LogicValidator


class VideoProcessor:
    """Classe pour traiter les vidéos de compteurs en temps réel."""
    
    def __init__(self, model_path='model/cnn_model.h5'):
        """
        Initialise le processeur vidéo.
        
        Args:
            model_path: Chemin vers le modèle CNN
        """
        self.predictor = DigitPredictor(model_path)
        self.validator = LogicValidator()
        self.cap: Optional[cv2.VideoCapture] = None
        self.meter_type: Optional[str] = None
        self.is_processing = False
        self.last_save_time = 0
        self.save_interval = 0.30  # Enregistrer toutes les 0.30 secondes
        self.history: List[Dict] = []
    
    def start_processing(self, video_path: str, meter_type: str):
        """
        Démarre le traitement d'une vidéo.
        
        Args:
            video_path: Chemin vers la vidéo
            meter_type: Type de compteur ('T1', 'T2', 'T3', 'T4')
        """
        self.meter_type = meter_type
        self.validator.reset()
        self.history = []
        self.last_save_time = time.time()
        
        # Ouvrir la vidéo
        self.cap = cv2.VideoCapture(video_path)
        if not self.cap.isOpened():
            raise ValueError(f"Impossible d'ouvrir la vidéo: {video_path}")
        
        self.is_processing = True
    
    def stop_processing(self):
        """Arrête le traitement vidéo."""
        self.is_processing = False
        if self.cap:
            self.cap.release()
            self.cap = None
    
    def process_frame(self) -> Optional[Dict]:
        """
        Traite une frame de la vidéo.
        
        Returns:
            Dictionnaire avec les résultats du traitement ou None si fin de vidéo
        """
        if not self.is_processing or not self.cap:
            return None
        
        ret, frame = self.cap.read()
        if not ret:
            return None
        
        # Dessiner les bounding boxes
        frame_with_boxes = draw_bounding_boxes(frame, self.meter_type)
        
        # Extraire les chiffres
        digit_images = extract_digits(frame, self.meter_type)
        
        # Prédire la valeur
        raw_value = self.predictor.predict_meter_value(digit_images)
        
        # Valider et corriger
        timestamp = datetime.now()
        status, corrected_value, final_value = self.validator.validate_and_correct(
            raw_value, timestamp
        )
        
        # Enregistrer dans l'historique toutes les 0.30 secondes
        current_time = time.time()
        if current_time - self.last_save_time >= self.save_interval:
            history_entry = {
                'timestamp': timestamp.isoformat(),
                'raw_value': raw_value,
                'status': status,
                'corrected_value': corrected_value,
                'final_value': final_value
            }
            self.history.append(history_entry)
            self.last_save_time = current_time
        
        # Encoder la frame en JPEG pour transmission
        _, buffer = cv2.imencode('.jpg', frame_with_boxes)
        frame_base64 = buffer.tobytes()
        
        return {
            'frame': frame_base64,
            'raw_value': raw_value,
            'status': status,
            'corrected_value': corrected_value,
            'final_value': final_value,
            'timestamp': timestamp.isoformat()
        }
    
    def get_history(self) -> List[Dict]:
        """Retourne l'historique complet des prédictions."""
        return self.history.copy()
    
    def get_frame_count(self) -> int:
        """Retourne le nombre total de frames dans la vidéo."""
        if self.cap:
            return int(self.cap.get(cv2.CAP_PROP_FRAME_COUNT))
        return 0
    
    def get_current_frame(self) -> int:
        """Retourne le numéro de la frame actuelle."""
        if self.cap:
            return int(self.cap.get(cv2.CAP_PROP_POS_FRAMES))
        return 0
    
    def get_fps(self) -> float:
        """Retourne le FPS de la vidéo."""
        if self.cap:
            return self.cap.get(cv2.CAP_PROP_FPS)
        return 30.0
