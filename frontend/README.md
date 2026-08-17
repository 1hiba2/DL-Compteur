# Frontend - Application React

## 🚀 Démarrage rapide

### 1. Installer les dépendances

```bash
npm install
```

### 2. Démarrer le serveur de développement

```bash
npm run dev
```

L'application démarre sur `http://localhost:3000`

## 📁 Structure

- `src/pages/` : Pages de l'application
  - `Welcome.jsx` : Page d'accueil avec bouton "Commencer"
  - `Dashboard.jsx` : Tableau de bord principal
- `src/components/` : Composants réutilisables
  - `MeterSelector.jsx` : Sélection du type de compteur (T1-T4)
  - `VideoPlayer.jsx` : Lecteur vidéo avec affichage temps réel
  - `PredictionTable.jsx` : Tableau d'historique des prédictions
- `src/services/api.js` : Client API pour communiquer avec le backend

## 🎨 Fonctionnalités

### Page d'accueil
- Message de bienvenue
- Bouton "Commencer" pour accéder au tableau de bord

### Tableau de bord
- Sélection du type de compteur (4 options avec images)
- Upload de vidéo
- Affichage vidéo en temps réel avec bounding boxes
- Affichage de la valeur détectée
- Tableau d'historique des prédictions

## 🔌 Communication avec le backend

Le frontend communique avec le backend via :
- `http://localhost:5000/api` (configuré dans `vite.config.js`)

Toutes les requêtes API sont gérées dans `src/services/api.js`.

## 🐛 Dépannage

### Erreur de connexion au backend

- Vérifiez que le serveur Flask est démarré sur le port 5000
- Vérifiez la configuration du proxy dans `vite.config.js`

### Erreur CORS

- Le backend doit avoir Flask-CORS installé et configuré
- Vérifiez que le backend accepte les requêtes depuis `http://localhost:3000`
