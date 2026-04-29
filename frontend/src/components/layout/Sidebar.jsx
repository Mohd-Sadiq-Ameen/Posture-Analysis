import React from 'react';
import { Link, useLocation } from 'react-router-dom';
import { 
  LayoutDashboard, 
  Camera, 
  BarChart3, 
  Users, 
  User,
  Settings,
  LogOut
} from 'lucide-react';
import { useUIStore } from "../../store/appStore";


const Sidebar = () => {
  const location = useLocation();
  const { isSidebarOpen, setSidebarOpen } = useUIStore();

  const menuItems = [
    { path: '/', label: 'Dashboard', icon: LayoutDashboard },
    { path: '/analysis', label: 'Posture Analysis', icon: Camera },
    { path: '/metrics', label: 'Body Metrics', icon: BarChart3 },
    { path: '/coaches', label: 'Find Coaches', icon: Users },
    { path: '/profile', label: 'My Profile', icon: User },
  ];

  const isActive = (path) => location.pathname === path;

  const menuContent = (
    <>
      {/* Menu Items */}
      <div className="flex-1 space-y-2 py-6">
        {menuItems.map(item => {
          const Icon = item.icon;
          return (
            <Link
              key={item.path}
              to={item.path}
              onClick={() => setSidebarOpen(false)}
              className={`flex items-center gap-4 px-6 py-3 rounded-lg transition-all group ${
                isActive(item.path)
                  ? 'bg-blue-600 text-white shadow-lg'
                  : 'text-slate-600 hover:bg-slate-100'
              }`}
            >
              <Icon className={`w-5 h-5 ${isActive(item.path) ? 'text-white' : 'text-slate-400 group-hover:text-blue-600'}`} />
              <span className="font-medium text-sm">{item.label}</span>
              {isActive(item.path) && (
                <div className="ml-auto w-2 h-2 bg-white rounded-full"></div>
              )}
            </Link>
          );
        })}
      </div>

      {/* Bottom Actions */}
      <div className="border-t border-slate-200 pt-4 space-y-2">
        <button className="w-full flex items-center gap-4 px-6 py-3 text-slate-600 hover:bg-slate-100 rounded-lg transition-all group">
          <Settings className="w-5 h-5 text-slate-400 group-hover:text-blue-600" />
          <span className="font-medium text-sm">Settings</span>
        </button>
        <button className="w-full flex items-center gap-4 px-6 py-3 text-slate-600 hover:bg-red-50 hover:text-red-600 rounded-lg transition-all group">
          <LogOut className="w-5 h-5 text-slate-400 group-hover:text-red-600" />
          <span className="font-medium text-sm">Logout</span>
        </button>
      </div>
    </>
  );

  return (
    <>
      {/* Desktop Sidebar */}
      <aside className="hidden md:flex fixed left-0 top-16 h-[calc(100vh-4rem)] w-64 bg-white border-r border-slate-200 flex-col">
        {menuContent}
      </aside>

      {/* Mobile Sidebar Overlay */}
      {isSidebarOpen && (
        <div
          className="fixed inset-0 bg-black bg-opacity-50 z-40 md:hidden"
          onClick={() => setSidebarOpen(false)}
        />
      )}

      {/* Mobile Sidebar */}
      <aside
        className={`fixed top-16 left-0 h-[calc(100vh-4rem)] w-64 bg-white border-r border-slate-200 flex flex-col z-40 transform transition-transform md:hidden ${
          isSidebarOpen ? 'translate-x-0' : '-translate-x-full'
        }`}
      >
        {menuContent}
      </aside>
    </>
  );
};

export default Sidebar;