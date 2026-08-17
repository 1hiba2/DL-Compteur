import React from 'react'
import './PredictionTable.css'

function PredictionTable({ history }) {
  const formatTimestamp = (timestamp) => {
    if (!timestamp) return '-'
    const date = new Date(timestamp)
    return date.toLocaleTimeString('fr-FR', {
      hour: '2-digit',
      minute: '2-digit',
      second: '2-digit',
      fractionalSecondDigits: 3
    })
  }

  return (
    <div className="prediction-table-container">
      <h3 className="table-title">Historique des prédictions</h3>
      {history.length === 0 ? (
        <div className="empty-state">
          Aucune donnée enregistrée. Les prédictions seront enregistrées toutes les 0.30 secondes.
        </div>
      ) : (
        <div className="table-wrapper">
          <table className="prediction-table">
            <thead>
              <tr>
                <th>Timestamp</th>
                <th>Valeur brute</th>
                <th>Statut</th>
                <th>Valeur corrigée</th>
                <th>Valeur finale</th>
              </tr>
            </thead>
            <tbody>
              {history.map((entry, index) => (
                <tr key={index}>
                  <td>{formatTimestamp(entry.timestamp)}</td>
                  <td className="raw-value">{entry.raw_value}</td>
                  <td>
                    <span className={`status-badge ${entry.status === 'OK' ? 'ok' : 'corrected'}`}>
                      {entry.status}
                    </span>
                  </td>
                  <td className="corrected-value">{entry.corrected_value}</td>
                  <td className="final-value">{entry.final_value}</td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      )}
    </div>
  )
}

export default PredictionTable
