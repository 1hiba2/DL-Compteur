import React from 'react'
import { useNavigate } from 'react-router-dom'
import './Welcome.css'

function Welcome() {
  const navigate = useNavigate()

  const handleStart = () => {
    navigate('/dashboard')
  }

  return (
    <div className="welcome-container">
      <div className="welcome-card">
        <h1 className="welcome-title">
          Bienvenue dans le système de détection des compteurs d'eau
        </h1>
        <p className="welcome-description">
          Application de détection et reconnaissance en temps réel des chiffres 
          d'un compteur d'eau à partir d'une vidéo
        </p>
        <button className="start-button" onClick={handleStart}>
          Commencer
        </button>
      </div>
    </div>
  )
}

export default Welcome
