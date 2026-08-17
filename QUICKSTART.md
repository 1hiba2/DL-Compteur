# 🚀 Guide de Démarrage Rapide

## Installation en 5 minutes

### Backend

```bash
cd backend

# Windows
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
python app.py
```

### Frontend (dans un nouveau terminal)

```bash
cd frontend
npm install
npm run dev
```

## Accès

- Frontend : http://localhost:3000
- Backend API : http://localhost:5000

## Utilisation

1. Ouvrir http://localhost:3000
2. Cliquer sur "Commencer"
3. Sélectionner un type de compteur (T1, T2, T3 ou T4)
4. Charger une vidéo
5. Observer les prédictions en temps réel !

## ⚠️ Important

- Le modèle CNN (`backend/model/cnn_model.h5`) est optionnel
- Un modèle placeholder sera créé automatiquement si absent
- Pour des prédictions réelles, entraînez et ajoutez votre propre modèle
