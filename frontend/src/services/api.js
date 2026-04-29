// /Users/homefolder/Desktop/t/Shamim/frontend/src/services/api.js
import axios from 'axios';
import toast from 'react-hot-toast';

const API_BASE_URL = 'http://localhost:5000/api';

export const apiClient = axios.create({
  baseURL: API_BASE_URL,
  timeout: 30000,
});

// Request interceptor
apiClient.interceptors.request.use(
  config => {
    // Add auth token if available
    const token = localStorage.getItem('authToken');
    if (token) {
      config.headers.Authorization = `Bearer ${token}`;
    }
    return config;
  },
  error => Promise.reject(error)
);

// Response interceptor
apiClient.interceptors.response.use(
  response => response,
  error => {
    if (error.response?.status === 401) {
      localStorage.removeItem('authToken');
      window.location.href = '/login';
    }
    return Promise.reject(error);
  }
);

// ==================== POSTURE ANALYSIS ====================
export const postureAPI = {
  analyze: async (imageFile) => {
    try {
      const formData = new FormData();
      formData.append('image', imageFile);
      
      const response = await apiClient.post('/analyze/posture', formData, {
        headers: { 'Content-Type': 'multipart/form-data' },
      });
      
      return response.data;
    } catch (error) {
      console.error('Posture analysis failed:', error);
      throw error;
    }
  },
};

// ==================== BODY METRICS ====================
export const metricsAPI = {
  calculate: async (bodyData) => {
    try {
      const response = await apiClient.post('/analyze/metrics', bodyData);
      return response.data;
    } catch (error) {
      console.error('Metrics calculation failed:', error);
      throw error;
    }
  },
};

// ==================== COMPREHENSIVE ANALYSIS ====================
export const analysisAPI = {
  comprehensive: async (imageFile, bodyData) => {
    try {
      const formData = new FormData();
      formData.append('image', imageFile);
      formData.append('metrics', JSON.stringify(bodyData));
      
      const response = await apiClient.post('/analyze/comprehensive', formData, {
        headers: { 'Content-Type': 'multipart/form-data' },
      });
      
      return response.data;
    } catch (error) {
      console.error('Comprehensive analysis failed:', error);
      throw error;
    }
  },
};

// ==================== COACHES ====================
export const coachesAPI = {
  getList: async (filters = {}) => {
    try {
      const response = await apiClient.get('/coaches', { params: filters });
      return response.data;
    } catch (error) {
      console.error('Failed to fetch coaches:', error);
      throw error;
    }
  },

  getDetails: async (coachId) => {
    try {
      const response = await apiClient.get(`/coaches/${coachId}`);
      return response.data;
    } catch (error) {
      console.error('Failed to fetch coach details:', error);
      throw error;
    }
  },

  bookSession: async (coachId, sessionData) => {
    try {
      const response = await apiClient.post(`/coaches/${coachId}/book`, sessionData);
      return response.data;
    } catch (error) {
      console.error('Failed to book session:', error);
      throw error;
    }
  },
};

// ==================== USER PROFILE ====================
export const userAPI = {
  getProfile: async () => {
    try {
      const response = await apiClient.get('/user/profile');
      return response.data;
    } catch (error) {
      console.error('Failed to fetch profile:', error);
      throw error;
    }
  },

  updateProfile: async (profileData) => {
    try {
      const response = await apiClient.put('/user/profile', profileData);
      return response.data;
    } catch (error) {
      console.error('Failed to update profile:', error);
      throw error;
    }
  },

  getAnalysisHistory: async () => {
    try {
      const response = await apiClient.get('/user/analysis-history');
      return response.data;
    } catch (error) {
      console.error('Failed to fetch analysis history:', error);
      throw error;
    }
  },
};

// ==================== UTILITY FUNCTIONS ====================
export const uploadFile = async (file) => {
  if (!file) {
    throw new Error('No file provided');
  }

  const maxSize = 10 * 1024 * 1024; // 10MB
  if (file.size > maxSize) {
    throw new Error('File size exceeds 10MB limit');
  }

  const validTypes = ['image/jpeg', 'image/png', 'image/gif'];
  if (!validTypes.includes(file.type)) {
    throw new Error('Only JPG, PNG, and GIF files are allowed');
  }

  return file;
};

export const handleAPIError = (error) => {
  if (error.response?.status === 400) {
    return error.response.data.error || 'Invalid request';
  }
  if (error.response?.status === 413) {
    return 'File size too large (max 10MB)';
  }
  if (error.response?.status === 500) {
    return 'Server error. Please try again later.';
  }
  if (error.code === 'ECONNABORTED') {
    return 'Request timeout. Please try again.';
  }
  return error.message || 'An error occurred';
};

export default apiClient;