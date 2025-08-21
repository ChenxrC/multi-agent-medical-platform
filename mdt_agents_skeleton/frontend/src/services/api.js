
import axios from 'axios'
import { BACKEND_HTTP } from './config'

export const api = axios.create({ baseURL: BACKEND_HTTP, timeout: 10000 })
export const ping = () => api.get('/health/')
export const startCase = (caseId, payload) => api.post(`/api/case/${caseId}/start`, payload)
export const sendUserMessage = (caseId, text) => api.post(`/api/case/${caseId}/message`, { text })
