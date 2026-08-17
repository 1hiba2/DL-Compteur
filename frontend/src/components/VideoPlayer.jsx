import React, { useRef, useEffect, useState } from 'react'
import './VideoPlayer.css'

function VideoPlayer({ videoFile, meterType, currentPrediction, isProcessing }) {
  const videoRef = useRef(null)
  const processedFrameRef = useRef(null)
  const [displayFrame, setDisplayFrame] = useState(null)

  useEffect(() => {
    if (videoFile && videoRef.current) {
      const url = URL.createObjectURL(videoFile)
      videoRef.current.src = url
      
      return () => {
        URL.revokeObjectURL(url)
      }
    }
  }, [videoFile])

  useEffect(() => {
    if (isProcessing && videoRef.current) {
      // Démarrer la lecture automatique
      videoRef.current.play().catch(err => {
        console.log('Auto-play prevented:', err)
      })
    }
  }, [isProcessing])

  // Afficher la frame traitée avec bounding boxes si disponible
  useEffect(() => {
    if (currentPrediction && currentPrediction.frame) {
      setDisplayFrame(currentPrediction.frame)
    }
  }, [currentPrediction])

  return (
    <div className="video-player-container">
      <div className="video-display">
        {displayFrame ? (
          <img
            src={displayFrame}
            alt="Frame traitée avec bounding boxes"
            className="processed-frame"
          />
        ) : (
          <video
            ref={videoRef}
            className="video-element"
            controls
            muted
            loop
          />
        )}
      </div>
      
      {currentPrediction && currentPrediction.final_value && (
        <div className="prediction-display">
          <div className="prediction-label">Valeur détectée:</div>
          <div className={`prediction-value ${currentPrediction.status === 'Corrigée' ? 'corrected' : ''}`}>
            {currentPrediction.final_value}
          </div>
          {currentPrediction.status && (
            <div className={`prediction-status ${currentPrediction.status === 'Corrigée' ? 'warning' : 'success'}`}>
              {currentPrediction.status}
            </div>
          )}
        </div>
      )}
    </div>
  )
}

export default VideoPlayer
