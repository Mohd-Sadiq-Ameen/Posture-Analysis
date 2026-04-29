import React, { useEffect } from 'react';
import { BrowserRouter as Router, Routes, Route, Navigate } from 'react-router-dom';
import toast, { Toaster } from 'react-hot-toast';

// Pages
import Dashboard from './pages/Dashboard';
import Analysis from './pages/Analysis';
import BodyMetrics from './pages/BodyMetrics';
import Coaches from './pages/Coaches';
import Results from './pages/Results';
import Profile from './pages/Profile';

// Components
import Navbar from './components/layout/Navbar';
import Sidebar from './components/layout/Sidebar';
import Footer from './components/layout/Footer';

// Services
import { apiClient } from './services/api';

// Store
import { useAppStore } from './store/appStore';

function App() {
  const setHealthStatus = useAppStore(state => state.setHealthStatus);

  useEffect(() => {
    // Check API health on app load
    const checkHealth = async () => {
      try {
        const response = await apiClient.get('/health');
        setHealthStatus('connected');
      } catch (error) {
        setHealthStatus('disconnected');
        toast.error('Backend API is not responding. Please check your connection.');
      }
    };

    checkHealth();
  }, [setHealthStatus]);

  return (
    <Router>
      <div className="min-h-screen bg-gradient-to-br from-slate-50 to-slate-100">
        <Navbar />
        
        <div className="flex flex-col md:flex-row pt-16">
          <Sidebar />
          
          <main className="flex-1 p-6 md:p-8 ml-0 md:ml-64">
            <Routes>
              <Route path="/" element={<Dashboard />} />
              <Route path="/analysis" element={<Analysis />} />
              <Route path="/metrics" element={<BodyMetrics />} />
              <Route path="/coaches" element={<Coaches />} />
              <Route path="/results/:id" element={<Results />} />
              <Route path="/profile" element={<Profile />} />
              <Route path="*" element={<Navigate to="/" />} />
            </Routes>
          </main>
        </div>

        <Footer />
        <Toaster position="bottom-right" />
      </div>
    </Router>
  );
}

export default App;