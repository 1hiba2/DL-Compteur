import axios from 'axios'

const API_BASE_URL = 'http://localhost:5000/api'

const api = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    'Content-Type': 'application/json'
  }
})

export const getMeterTypes = async () => {
  const response = await api.get('/meter-types')
  return response.data
}

export const uploadVideo = async (file, meterType) => {
  const formData = new FormData()
  formData.append('video', file)
  formData.append('meter_type', meterType)
  
  const response = await api.post('/upload-video', formData, {
    headers: {
      'Content-Type': 'multipart/form-data'
    }
  })
  return response.data
}

export const processFrame = async () => {
  const response = await api.get('/process-frame')
  return response.data
}

export const getHistory = async () => {
  const response = await api.get('/history')
  return response.data
}

export const stopProcessing = async () => {
  const response = await api.post('/stop-processing')
  return response.data
}

export const getStatus = async () => {
  const response = await api.get('/status')
  return response.data
}

// Fonction pour traiter une frame depuis le frontend
export const processFrameFromImage = async (imageDataUrl, meterType) => {
  // Convertir data URL en blob
  const response = await fetch(imageDataUrl)
  const blob = await response.blob()
  
  // Créer un fichier temporaire pour l'upload
  const file = new File([blob], 'frame.jpg', { type: 'image/jpeg' })
  
  // Upload et traitement
  const uploadResult = await uploadVideo(file, meterType)
  
  if (uploadResult.error) {
    throw new Error(uploadResult.error)
  }
  
  // Traiter la frame
  const frameResult = await processFrame()
  return frameResult
}

export default api
