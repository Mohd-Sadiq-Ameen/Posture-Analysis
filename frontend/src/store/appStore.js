import { create } from 'zustand';

export const useAppStore = create((set) => ({
  // Auth state
  user: null,
  isAuthenticated: false,
  authToken: localStorage.getItem('authToken') || null,

  setUser: (user) => set({ user }),
  setAuthenticated: (isAuthenticated, token = null) => {
    if (isAuthenticated && token) {
      localStorage.setItem('authToken', token);
    } else {
      localStorage.removeItem('authToken');
    }
    set({ isAuthenticated, authToken: token });
  },

  // Analysis history
  analyses: [],
  addAnalysis: (analysis) => set((state) => ({
    analyses: [analysis, ...state.analyses],
  })),
  
  removeAnalysis: (analysisId) => set((state) => ({
    analyses: state.analyses.filter(a => a.id !== analysisId),
  })),

  // Current analysis
  currentAnalysis: null,
  setCurrentAnalysis: (analysis) => set({ currentAnalysis: analysis }),

  // Body metrics
  bodyMetrics: {
    height: null,
    weight: null,
    chest: null,
    waist: null,
    hip: null,
    age: null,
    gender: null,
  },
  
  setBodyMetrics: (metrics) => set({ bodyMetrics: metrics }),

  // UI state
  isLoading: false,
  setIsLoading: (isLoading) => set({ isLoading }),

  notification: null,
  setNotification: (notification) => set({ notification }),

  // API health
  healthStatus: 'unknown', // 'connected', 'disconnected', 'unknown'
  setHealthStatus: (status) => set({ healthStatus: status }),

  // Coaches
  coaches: [],
  setCoaches: (coaches) => set({ coaches }),

  // Sidebar state
  isSidebarOpen: false,
  setSidebarOpen: (isOpen) => set({ isSidebarOpen: isOpen }),

  // Reset store
  reset: () => set({
    user: null,
    isAuthenticated: false,
    analyses: [],
    currentAnalysis: null,
    isLoading: false,
    notification: null,
  }),
}));

// Store hooks for common operations
export const useAnalysisHistory = () => {
  const { analyses, addAnalysis, removeAnalysis } = useAppStore();
  return { analyses, addAnalysis, removeAnalysis };
};

export const useAuthStore = () => {
  const { user, isAuthenticated, authToken, setUser, setAuthenticated } = useAppStore();
  return { user, isAuthenticated, authToken, setUser, setAuthenticated };
};

export const useBodyMetrics = () => {
  const { bodyMetrics, setBodyMetrics } = useAppStore();
  return { bodyMetrics, setBodyMetrics };
};

export const useUIStore = () => {
  const { isLoading, setIsLoading, notification, setNotification, isSidebarOpen, setSidebarOpen } = useAppStore();
  return { isLoading, setIsLoading, notification, setNotification, isSidebarOpen, setSidebarOpen };
};

export default useAppStore;

////Users/homefolder/Desktop/t/Shamim/frontend/src/store/appStore.js