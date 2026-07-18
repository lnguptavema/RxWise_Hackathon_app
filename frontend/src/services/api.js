import axios from 'axios';

const api = axios.create({
  baseURL: import.meta.env.VITE_API_BASE_URL || 'http://localhost:8000',
});

export const analyzePrescription = (formData) =>
  api.post('/api/analyze', formData, {
    headers: { 'Content-Type': 'multipart/form-data' },
  });

export default api;
