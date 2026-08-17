import React from 'react'
import './MeterSelector.css'

function MeterSelector({ selectedMeter, onSelectMeter }) {
  const meterTypes = [
    { id: 'T1', name: 'T1' },
    { id: 'T2', name: 'T2' },
    { id: 'T3', name: 'T3' },
    { id: 'T4', name: 'T4' }
  ]

  return (
    <div className="meter-selector">
      <h2 className="selector-title">Sélectionnez le type de compteur</h2>
      <div className="meter-grid">
        {meterTypes.map((meter) => (
          <div
            key={meter.id}
            className={`meter-card ${selectedMeter === meter.id ? 'selected' : ''}`}
            onClick={() => onSelectMeter(meter.id)}
          >
            <div className="meter-image-placeholder">
              <span className="meter-icon">🔢</span>
              <p className="meter-label">Compteur {meter.name}</p>
            </div>
            <div className="meter-name">{meter.name}</div>
          </div>
        ))}
      </div>
    </div>
  )
}

export default MeterSelector
