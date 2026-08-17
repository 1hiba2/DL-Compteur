"""
Module de validation logique des prédictions.
Un compteur d'eau ne diminue jamais.
"""

from datetime import datetime
from typing import Optional, Tuple


class LogicValidator:
    """Classe pour valider et corriger les prédictions selon la logique métier."""
    
    def __init__(self):
        """Initialise le validateur avec l'historique."""
        self.last_valid_value: Optional[str] = None
        self.last_timestamp: Optional[datetime] = None
        self.prediction_history = []  # Pour lissage/majorité
    
    def validate_and_correct(self, raw_value: str, timestamp: datetime) -> Tuple[str, str, str]:
        """
        Valide et corrige une prédiction selon la logique métier.
        
        Args:
            raw_value: Valeur brute prédite (string de 8 chiffres)
            timestamp: Horodatage de la prédiction
        
        Returns:
            Tuple (status, corrected_value, final_value)
            - status: "OK" ou "Corrigée"
            - corrected_value: Valeur après correction
            - final_value: Valeur finale validée
        """
        # Ajouter à l'historique pour lissage
        self.prediction_history.append((raw_value, timestamp))
        
        # Garder seulement les 5 dernières prédictions
        if len(self.prediction_history) > 5:
            self.prediction_history.pop(0)
        
        # Si c'est la première prédiction, accepter
        if self.last_valid_value is None:
            self.last_valid_value = raw_value
            self.last_timestamp = timestamp
            return "OK", raw_value, raw_value
        
        # Vérifier si la valeur est logiquement cohérente (ne diminue pas)
        if self._is_value_valid(raw_value):
            # Valeur valide
            self.last_valid_value = raw_value
            self.last_timestamp = timestamp
            return "OK", raw_value, raw_value
        else:
            # Valeur invalide - appliquer correction
            corrected_value = self._correct_value(raw_value)
            self.last_timestamp = timestamp
            return "Corrigée", corrected_value, corrected_value
    
    def _is_value_valid(self, value: str) -> bool:
        """
        Vérifie si une valeur est logiquement valide (ne diminue pas).
        
        Args:
            value: Valeur à vérifier (string de 8 chiffres)
        
        Returns:
            True si la valeur est valide, False sinon
        """
        if self.last_valid_value is None:
            return True
        
        try:
            current = int(value)
            last = int(self.last_valid_value)
            
            # Un compteur ne diminue jamais
            return current >= last
        except ValueError:
            # Si conversion échoue, considérer comme invalide
            return False
    
    def _correct_value(self, invalid_value: str) -> str:
        """
        Corrige une valeur invalide.
        
        Stratégie:
        1. Conserver la valeur précédente si la nouvelle est inférieure
        2. Utiliser un lissage basé sur l'historique si disponible
        
        Args:
            invalid_value: Valeur invalide à corriger
        
        Returns:
            Valeur corrigée
        """
        # Stratégie 1: Conserver la dernière valeur valide
        if self.last_valid_value is not None:
            # Essayer de trouver une valeur cohérente dans l'historique
            for hist_value, _ in reversed(self.prediction_history):
                try:
                    if self._is_value_valid(hist_value):
                        return hist_value
                except:
                    continue
            
            # Si aucune valeur valide dans l'historique, garder la dernière
            return self.last_valid_value
        
        # Fallback: retourner la valeur invalide (ne devrait pas arriver)
        return invalid_value
    
    def reset(self):
        """Réinitialise le validateur (nouveau compteur ou nouvelle session)."""
        self.last_valid_value = None
        self.last_timestamp = None
        self.prediction_history = []
