# Backend - Application Flask

## 🚀 Démarrage rapide

### 1. Créer et activer l'environnement virtuel

```bash
# Windows
python -m venv .venv
.venv\Scripts\activate

# Linux / macOS
python3 -m venv .venv
source .venv/bin/activate
```

### 2. Installer les dépendances

```bash
pip install -r requirements.txt
```

### 3. Ajouter le modèle CNN

Placez votre modèle entraîné `cnn_model.h5` dans le dossier `model/`.

Si vous n'avez pas de modèle, un modèle placeholder sera créé automatiquement (non entraîné).

### 4. Démarrer le serveur

```bash
python app.py
```

Le serveur démarre sur `http://localhost:5000`

## 📁 Structure

- `app.py` : Application Flask principale avec toutes les routes API
- `config/digit_borders.py` : Configuration des zones de découpe pour chaque type de compteur
- `services/` : Modules de traitement
  - `video_processor.py` : Traitement vidéo en temps réel
  - `digit_extractor.py` : Extraction des chiffres depuis les frames
  - `preprocessing.py` : Prétraitement des images (fonction exacte requise)
  - `predictor.py` : Prédictions avec le modèle CNN
  - `logic_validator.py` : Validation logique (compteur ne diminue jamais)

## 🔌 API Endpoints

- `GET /` : Statut de l'API
- `GET /api/meter-types` : Liste des types de compteurs
- `POST /api/upload-video` : Upload d'une vidéo
- `GET /api/process-frame` : Traiter une frame
- `GET /api/history` : Historique des prédictions
- `POST /api/stop-processing` : Arrêter le traitement
- `GET /api/status` : Statut du traitement

## ⚙️ Configuration

### Zones de découpe

Modifiez `config/digit_borders.py` pour ajuster les zones de découpe des chiffres.

### Prétraitement

La fonction `preprocess_image_from_array` dans `services/preprocessing.py` est utilisée exactement comme spécifié dans les exigences.

### Validation logique

Le système empêche les valeurs décroissantes dans `services/logic_validator.py`.

## 🐛 Dépannage

### Erreur d'import

Assurez-vous que :
- L'environnement virtuel est activé
- Vous exécutez depuis le dossier `backend`
- Toutes les dépendances sont installées

### Modèle non trouvé

Un modèle placeholder sera créé automatiquement. Remplacez-le par votre modèle entraîné.
