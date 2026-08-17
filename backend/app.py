"""
Application Flask principale pour la détection et reconnaissance des compteurs d'eau.
"""

from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
import os
import sys
import base64
import threading
import time

# Ajouter le répertoire courant au path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from services.video_processor import VideoProcessor

app = Flask(__name__)
CORS(app)  # Autoriser les requêtes cross-origin pour React

# Configuration
UPLOAD_FOLDER = 'uploads'
ALLOWED_EXTENSIONS = {'mp4', 'avi', 'mov', 'mkv', 'webm'}

# Créer le dossier uploads s'il n'existe pas
os.makedirs(UPLOAD_FOLDER, exist_ok=True)
os.makedirs('model', exist_ok=True)

# Instance globale du processeur vidéo
video_processor = VideoProcessor()

# Thread pour le traitement vidéo
processing_thread = None
processing_active = False


def allowed_file(filename):
    """Vérifie si le fichier a une extension autorisée."""
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS


@app.route('/')
def index():
    """Route de base."""
    return jsonify({
        'message': 'API de détection des compteurs d\'eau',
        'status': 'running'
    })


@app.route('/api/meter-types', methods=['GET'])
def get_meter_types():
    """Retourne la liste des types de compteurs disponibles."""
    return jsonify({
        'meter_types': [
            {'id': 'T1', 'name': 'T1'},
            {'id': 'T2', 'name': 'T2'},
            {'id': 'T3', 'name': 'T3'},
            {'id': 'T4', 'name': 'T4'}
        ]
    })


@app.route('/api/upload-video', methods=['POST'])
def upload_video():
    """Upload une vidéo et démarre le traitement."""
    global video_processor, processing_thread, processing_active
    
    if 'video' not in request.files:
        return jsonify({'error': 'Aucun fichier vidéo fourni'}), 400
    
    file = request.files['video']
    meter_type = request.form.get('meter_type', 'T1')
    
    if file.filename == '':
        return jsonify({'error': 'Aucun fichier sélectionné'}), 400
    
    if not allowed_file(file.filename):
        return jsonify({'error': 'Format de fichier non autorisé'}), 400
    
    if meter_type not in ['T1', 'T2', 'T3', 'T4']:
        return jsonify({'error': 'Type de compteur invalide'}), 400
    
    # Sauvegarder le fichier
    filename = f"{meter_type}_{int(time.time())}_{file.filename}"
    filepath = os.path.join(UPLOAD_FOLDER, filename)
    file.save(filepath)
    
    # Arrêter le traitement précédent s'il existe
    if processing_active:
        video_processor.stop_processing()
        processing_active = False
    
    # Démarrer le nouveau traitement
    try:
        video_processor.start_processing(filepath, meter_type)
        processing_active = True
        
        return jsonify({
            'message': 'Vidéo uploadée avec succès',
            'filename': filename,
            'meter_type': meter_type,
            'fps': video_processor.get_fps(),
            'frame_count': video_processor.get_frame_count()
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/api/process-frame', methods=['GET'])
def process_frame():
    """Traite une frame et retourne les résultats."""
    global video_processor, processing_active
    
    if not processing_active:
        return jsonify({'error': 'Aucun traitement vidéo actif'}), 400
    
    result = video_processor.process_frame()
    
    if result is None:
        # Fin de la vidéo
        processing_active = False
        video_processor.stop_processing()
        return jsonify({
            'finished': True,
            'message': 'Fin de la vidéo'
        })
    
    # Encoder la frame en base64
    frame_base64 = base64.b64encode(result['frame']).decode('utf-8')
    
    return jsonify({
        'finished': False,
        'frame': f'data:image/jpeg;base64,{frame_base64}',
        'raw_value': result['raw_value'],
        'status': result['status'],
        'corrected_value': result['corrected_value'],
        'final_value': result['final_value'],
        'timestamp': result['timestamp'],
        'current_frame': video_processor.get_current_frame(),
        'total_frames': video_processor.get_frame_count()
    })


@app.route('/api/history', methods=['GET'])
def get_history():
    """Retourne l'historique complet des prédictions."""
    global video_processor
    
    history = video_processor.get_history()
    return jsonify({'history': history})


@app.route('/api/stop-processing', methods=['POST'])
def stop_processing():
    """Arrête le traitement vidéo en cours."""
    global video_processor, processing_active
    
    video_processor.stop_processing()
    processing_active = False
    
    return jsonify({'message': 'Traitement arrêté'})


@app.route('/api/status', methods=['GET'])
def get_status():
    """Retourne le statut du traitement."""
    global processing_active, video_processor
    
    return jsonify({
        'processing': processing_active,
        'current_frame': video_processor.get_current_frame() if processing_active else 0,
        'total_frames': video_processor.get_frame_count() if processing_active else 0
    })


if __name__ == '__main__':
    print("🚀 Démarrage de l'application Flask...")
    print("📁 Assurez-vous d'avoir activé l'environnement virtuel .venv")
    print("📦 Installez les dépendances avec: pip install -r requirements.txt")
    app.run(debug=True, host='0.0.0.0', port=5000, threaded=True)
