# Application Web de Détection et Reconnaissance en Temps Réel des Chiffres d'un Compteur d'Eau

Application web complète pour la détection et reconnaissance en temps réel des chiffres d'un compteur d'eau à partir d'une vidéo, utilisant Flask (backend) et React (frontend).

## 🎯 Fonctionnalités

- ✅ Détection des chiffres d'un compteur d'eau à partir d'une vidéo
- ✅ Reconnaissance automatique des chiffres avec un modèle CNN pré-entraîné
- ✅ Affichage en temps réel de la valeur du compteur
- ✅ Correction logique des prédictions (un compteur ne diminue jamais)
- ✅ Historisation des valeurs détectées toutes les 0.30 secondes
- ✅ Support de 4 types de compteurs (T1, T2, T3, T4) avec zones de découpe spécifiques

## 📁 Structure du Projet

```
DL_Compteur/
├── backend/                 # Application Flask
│   ├── .venv/              # Environnement virtuel (à créer)
│   ├── app.py              # Application Flask principale
│   ├── requirements.txt    # Dépendances Python
│   ├── config/
│   │   └── digit_borders.py  # Zones de découpe des chiffres
│   ├── services/
│   │   ├── video_processor.py    # Traitement vidéo
│   │   ├── digit_extractor.py    # Extraction des chiffres
│   │   ├── preprocessing.py      # Prétraitement des images
│   │   ├── predictor.py           # Prédictions CNN
│   │   └── logic_validator.py     # Validation logique
│   └── model/
│       └── cnn_model.h5     # Modèle CNN (à ajouter)
│
└── frontend/                # Application React
    ├── src/
    │   ├── pages/
    │   │   ├── Welcome.jsx      # Page d'accueil
    │   │   └── Dashboard.jsx    # Tableau de bord
    │   ├── components/
    │   │   ├── MeterSelector.jsx    # Sélection du compteur
    │   │   ├── VideoPlayer.jsx     # Lecteur vidéo
    │   │   └── PredictionTable.jsx # Tableau des prédictions
    │   ├── services/
    │   │   └── api.js            # API client
    │   └── App.jsx
    └── package.json
```

## 🚀 Installation et Démarrage

### Prérequis

- Python 3.8 ou supérieur
- Node.js 16 ou supérieur
- npm ou yarn

### Backend (Flask)

1. **Naviguer vers le dossier backend :**
   ```bash
   cd backend
   ```

2. **Créer l'environnement virtuel :**
   ```bash
   # Windows
   python -m venv .venv
   
   # Linux / macOS
   python3 -m venv .venv
   ```

3. **Activer l'environnement virtuel :**
   ```bash
   # Windows
   .venv\Scripts\activate
   
   # Linux / macOS
   source .venv/bin/activate
   ```

4. **Installer les dépendances :**
   ```bash
   pip install -r requirements.txt
   ```

5. **Ajouter votre modèle CNN :**
   - Placez votre modèle entraîné `cnn_model.h5` dans le dossier `backend/model/`
   - Si vous n'avez pas de modèle, un modèle placeholder sera créé automatiquement (non entraîné)

6. **Démarrer le serveur Flask :**
   ```bash
   python app.py
   ```
   
   Le serveur démarre sur `http://localhost:5000`

### Frontend (React)

1. **Naviguer vers le dossier frontend :**
   ```bash
   cd frontend
   ```

2. **Installer les dépendances :**
   ```bash
   npm install
   ```

3. **Démarrer le serveur de développement :**
   ```bash
   npm run dev
   ```
   
   L'application démarre sur `http://localhost:3000`

## 📖 Utilisation

1. **Accéder à l'application :**
   - Ouvrir `http://localhost:3000` dans votre navigateur

2. **Page d'accueil :**
   - Cliquer sur le bouton "Commencer"

3. **Sélection du compteur :**
   - Choisir le type de compteur (T1, T2, T3 ou T4)
   - Chaque type a des zones de découpe spécifiques prédéfinies

4. **Charger une vidéo :**
   - Cliquer sur "📹 Charger une vidéo"
   - Sélectionner une vidéo du compteur

5. **Traitement en temps réel :**
   - La vidéo se lit automatiquement
   - Les bounding boxes sont dessinées en temps réel
   - La valeur détectée s'affiche au-dessus de la vidéo
   - L'historique s'enregistre toutes les 0.30 secondes

6. **Visualiser l'historique :**
   - Le tableau sous la vidéo affiche toutes les prédictions enregistrées
   - Colonnes : Timestamp, Valeur brute, Statut, Valeur corrigée, Valeur finale

## 🔧 Configuration

### Zones de découpe des chiffres

Les zones sont définies dans `backend/config/digit_borders.py` pour chaque type de compteur :
- **T1** : 8 zones de découpe
- **T2** : 8 zones de découpe
- **T3** : 8 zones de découpe
- **T4** : 8 zones de découpe

Chaque zone est définie par un tuple `(x, y, width, height)`.

### Prétraitement des images

La fonction de prétraitement est définie dans `backend/services/preprocessing.py` :
- Conversion en niveaux de gris
- Redimensionnement à 20x32 pixels
- Normalisation des valeurs entre 0 et 1

### Validation logique

Le système de validation dans `backend/services/logic_validator.py` :
- Vérifie que la valeur ne diminue jamais (compteur d'eau)
- Corrige automatiquement les valeurs incohérentes
- Conserve l'historique pour un lissage éventuel

## 🧪 Modèle CNN

### Modèle placeholder

Si aucun modèle n'est fourni, un modèle placeholder est créé automatiquement. Ce modèle :
- N'est **pas entraîné** (poids aléatoires)
- Sert uniquement au développement et aux tests
- Doit être remplacé par votre modèle entraîné

### Format du modèle

- Format : `.h5` (Keras/TensorFlow)
- Input : `(1, 32, 20, 1)` - Image en niveaux de gris 20x32
- Output : `(10,)` - Probabilités pour les 10 classes (0-9)

### Entraîner votre modèle

1. Préparer un dataset d'images de chiffres (0-9)
2. Utiliser la fonction `preprocess_image_from_array` pour le prétraitement
3. Entraîner un modèle CNN avec TensorFlow/Keras
4. Sauvegarder le modèle au format `.h5`
5. Placer le modèle dans `backend/model/cnn_model.h5`

## 🐛 Dépannage

### Erreur d'import Python

Si vous rencontrez des erreurs d'import, assurez-vous que :
- L'environnement virtuel est activé
- Vous êtes dans le dossier `backend` lors de l'exécution
- Toutes les dépendances sont installées

### Le modèle n'est pas trouvé

- Vérifiez que `backend/model/cnn_model.h5` existe
- Un modèle placeholder sera créé automatiquement si absent
- Remplacez-le par votre modèle entraîné pour de vraies prédictions

### Erreur CORS

- Le backend doit être démarré avant le frontend
- Vérifiez que Flask-CORS est installé
- Le proxy est configuré dans `vite.config.js`

### La vidéo ne se charge pas

- Vérifiez le format de la vidéo (mp4, avi, mov, mkv, webm)
- Assurez-vous que le serveur backend est actif
- Vérifiez la console du navigateur pour les erreurs

## 📝 Notes importantes

- ⚠️ **Environnement virtuel obligatoire** : Toutes les dépendances Python doivent être installées dans `.venv`
- ⚠️ **Modèle requis** : Pour des prédictions réelles, un modèle CNN entraîné est nécessaire
- ⚠️ **Validation logique** : Le système empêche les valeurs décroissantes (comportement d'un compteur d'eau)
- ⚠️ **Historisation** : Les prédictions sont enregistrées toutes les 0.30 secondes

## 🛠️ Technologies utilisées

### Backend
- Flask 3.0.0
- OpenCV 4.8.1.78
- TensorFlow 2.14.0
- Keras 3.10.0
- NumPy 1.24.3
- Pillow 10.1.0

### Frontend
- React 18.2.0
- React Router 6.20.0
- Axios 1.6.2
- Vite 5.0.8

## 📄 Licence

Ce projet est développé dans le cadre d'un PFE / mémoire / projet industriel.

## 👨‍💻 Développement

Pour contribuer ou modifier le projet :

1. Créer une branche pour vos modifications
2. Tester vos changements localement
3. Vérifier que tous les tests passent
4. Créer une pull request

---

**Bon développement ! 🚀**
