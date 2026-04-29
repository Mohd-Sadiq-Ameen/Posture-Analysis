import React from 'react';
import { Link } from 'react-router-dom';
import { Menu, X, Activity } from 'lucide-react';
import { useUIStore } from "../../store/appStore";
const Navbar = () => {
  const { isSidebarOpen, setSidebarOpen } = useUIStore();

  return (
    <nav className="fixed top-0 left-0 right-0 h-16 bg-gradient-to-r from-blue-600 to-blue-700 shadow-lg z-50">
      <div className="flex items-center justify-between h-full px-6">
        {/* Logo and Brand */}
        <Link to="/" className="flex items-center gap-2 group">
          <div className="p-2 bg-white rounded-lg group-hover:scale-110 transition-transform">
            <Activity className="w-6 h-6 text-blue-600" />
          </div>
          <div className="hidden sm:block">
            <h1 className="text-xl font-bold text-white">PostureAnalyzer</h1>
            <p className="text-xs text-blue-100">Health Coaching Platform</p>
          </div>
        </Link>

        {/* Desktop Menu */}
        <div className="hidden md:flex items-center gap-8">
          <Link to="/" className="text-blue-50 hover:text-white transition-colors text-sm font-medium">
            Dashboard
          </Link>
          <Link to="/analysis" className="text-blue-50 hover:text-white transition-colors text-sm font-medium">
            Analysis
          </Link>
          <Link to="/coaches" className="text-blue-50 hover:text-white transition-colors text-sm font-medium">
            Coaches
          </Link>
          <Link to="/profile" className="text-blue-50 hover:text-white transition-colors text-sm font-medium">
            Profile
          </Link>
        </div>

        {/* Right side actions */}
        <div className="flex items-center gap-4">
          <div className="hidden sm:flex items-center gap-2 px-3 py-1 bg-blue-500 rounded-full">
            <div className="w-2 h-2 bg-green-400 rounded-full animate-pulse"></div>
            <span className="text-xs text-white font-medium">Online</span>
          </div>

          {/* Mobile menu button */}
          <button
            onClick={() => setSidebarOpen(!isSidebarOpen)}
            className="md:hidden p-2 hover:bg-blue-500 rounded-lg transition-colors"
          >
            {isSidebarOpen ? (
              <X className="w-6 h-6 text-white" />
            ) : (
              <Menu className="w-6 h-6 text-white" />
            )}
          </button>
        </div>
      </div>
    </nav>
  );
};

export default Navbar;