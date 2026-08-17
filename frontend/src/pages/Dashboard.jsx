import React, { useState, useEffect, useRef } from 'react'
import MeterSelector from '../components/MeterSelector'
import VideoPlayer from '../components/VideoPlayer'
import PredictionTable from '../components/PredictionTable'
import { uploadVideo, processFrame, getHistory, stopProcessing } from '../services/api'
import './Dashboard.css'

function Dashboard() {
  const [selectedMeter, setSelectedMeter] = useState(null)
  const [videoFile, setVideoFile] = useState(null)
  const [isProcessing, setIsProcessing] = useState(false)
  const [history, setHistory] = useState([])
  const [currentPrediction, setCurrentPrediction] = useState(null)
  const processingRef = useRef(false)
  const videoUploadedRef = useRef(false)

  useEffect(() => {
    // Récupérer l'historique toutes les secondes
    const historyInterval = setInterval(async () => {
      if (isProcessing) {
        try {
          const response = await getHistory()
          setHistory(response.history || [])
        } catch (error) {
          console.error('Erreur lors de la récupération de l\'historique:', error)
        }
      }
    }, 1000)

    return () => clearInterval(historyInterval)
  }, [isProcessing])

  const handleMeterSelect = (meterType) => {
    setSelectedMeter(meterType)
    // Réinitialiser l'état si on change de compteur
    if (isProcessing) {
      handleStopProcessing()
    }
    setVideoFile(null)
    videoUploadedRef.current = false
    setHistory([])
    setCurrentPrediction(null)
  }

  const handleVideoSelect = async (event) => {
    const file = event.target.files[0]
    if (!file) return

    if (!selectedMeter) {
      alert('Veuillez d\'abord sélectionner un type de compteur')
      return
    }

    setVideoFile(file)
    videoUploadedRef.current = false

    // Upload la vidéo
    try {
      await uploadVideo(file, selectedMeter)
      videoUploadedRef.current = true
      setIsProcessing(true)
      // Démarrer le traitement après un court délai pour s'assurer que l'état est mis à jour
      setTimeout(() => {
        startProcessing()
      }, 100)
    } catch (error) {
      console.error('Erreur lors de l\'upload:', error)
      alert('Erreur lors de l\'upload de la vidéo: ' + error.message)
    }
  }

  const startProcessing = async () => {
    if (processingRef.current) return
    processingRef.current = true

    const processLoop = async () => {
      while (processingRef.current) {
        try {
          const result = await processFrame()
          
          if (result.finished) {
            setIsProcessing(false)
            processingRef.current = false
            break
          }

          setCurrentPrediction({
            final_value: result.final_value,
            status: result.status,
            raw_value: result.raw_value,
            corrected_value: result.corrected_value,
            timestamp: result.timestamp,
            frame: result.frame  // Frame avec bounding boxes
          })

          // Récupérer l'historique
          const historyResponse = await getHistory()
          setHistory(historyResponse.history || [])

          // Attendre avant la prochaine frame (ajuster selon FPS)
          await new Promise(resolve => setTimeout(resolve, 100))
        } catch (error) {
          console.error('Erreur lors du traitement:', error)
          // Si erreur, arrêter le traitement
          if (error.response && error.response.status === 400) {
            setIsProcessing(false)
            processingRef.current = false
            break
          }
          await new Promise(resolve => setTimeout(resolve, 500))
        }
      }
    }

    processLoop()
  }

  const handleStopProcessing = async () => {
    processingRef.current = false
    setIsProcessing(false)
    try {
      await stopProcessing()
    } catch (error) {
      console.error('Erreur lors de l\'arrêt:', error)
    }
  }


  return (
    <div className="dashboard-container">
      <div className="dashboard-content">
        <h1 className="dashboard-title">Tableau de bord - Détection de compteur</h1>
        
        <MeterSelector
          selectedMeter={selectedMeter}
          onSelectMeter={handleMeterSelect}
        />

        {selectedMeter && (
          <div className="video-upload-section">
            <label className="upload-button">
              <input
                type="file"
                accept="video/*"
                onChange={handleVideoSelect}
                style={{ display: 'none' }}
              />
              📹 Charger une vidéo
            </label>
            {videoFile && (
              <span className="video-file-name">{videoFile.name}</span>
            )}
          </div>
        )}

        {videoFile && selectedMeter && (
          <VideoPlayer
            videoFile={videoFile}
            meterType={selectedMeter}
            currentPrediction={currentPrediction}
            isProcessing={isProcessing}
          />
        )}

        {isProcessing && (
          <button className="stop-button" onClick={handleStopProcessing}>
            ⏹ Arrêter le traitement
          </button>
        )}

        <PredictionTable history={history} />
      </div>
    </div>
  )
}

export default Dashboard
