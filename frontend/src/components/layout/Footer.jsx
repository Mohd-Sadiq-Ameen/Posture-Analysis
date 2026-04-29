import React from 'react';
import { Heart, Mail, Phone, MapPin } from 'lucide-react';

const Footer = () => {
  return (
    <footer className="bg-gradient-to-b from-slate-900 to-slate-950 text-slate-300 mt-16 md:ml-64 border-t border-slate-800">
      <div className="max-w-7xl mx-auto px-6 py-14">
        <div className="grid grid-cols-1 md:grid-cols-4 gap-10 mb-10">
          {/* About */}
          <div className="space-y-4">
            <h3 className="text-white font-semibold text-lg flex items-center gap-2 tracking-tight">
              <Heart className="w-5 h-5 text-red-500" />
              PostureAnalyzer
            </h3>
            <p className="text-sm text-slate-400 leading-relaxed">
              AI-powered posture analysis platform designed to improve biomechanics, reduce injury risk, and enhance performance.
            </p>
          </div>

          {/* Quick Links */}
          <div>
            <h4 className="text-white font-medium mb-4 text-sm uppercase tracking-wide text-slate-200">Quick Links</h4>
            <ul className="space-y-2 text-sm">
              {['Dashboard','Analysis','Coaches','Blog'].map((item) => (
                <li key={item}>
                  <a
                    href="/"
                    className="text-slate-400 hover:text-blue-400 transition duration-200 ease-in-out hover:translate-x-1 inline-block"
                  >
                    {item}
                  </a>
                </li>
              ))}
            </ul>
          </div>

          {/* Resources */}
          <div>
            <h4 className="text-white font-medium mb-4 text-sm uppercase tracking-wide text-slate-200">Resources</h4>
            <ul className="space-y-2 text-sm">
              {['Documentation','FAQ','Support','Privacy Policy'].map((item) => (
                <li key={item}>
                  <a
                    href="/"
                    className="text-slate-400 hover:text-blue-400 transition duration-200 ease-in-out hover:translate-x-1 inline-block"
                  >
                    {item}
                  </a>
                </li>
              ))}
            </ul>
          </div>

          {/* Contact */}
          <div>
            <h4 className="text-white font-medium mb-4 text-sm uppercase tracking-wide text-slate-200">Contact</h4>
            <div className="space-y-4 text-sm">
              <div className="flex items-center gap-3 group">
                <Mail className="w-4 h-4 text-slate-400 group-hover:text-blue-400 transition" />
                <a
                  href="mailto:support@postureanalyzer.com"
                  className="text-slate-400 group-hover:text-blue-400 transition"
                >
                  support@postureanalyzer.com
                </a>
              </div>

              <div className="flex items-center gap-3 group">
                <Phone className="w-4 h-4 text-slate-400 group-hover:text-blue-400 transition" />
                <a
                  href="tel:+919876543210"
                  className="text-slate-400 group-hover:text-blue-400 transition"
                >
                  +91 9876543210
                </a>
              </div>

              <div className="flex items-center gap-3">
                <MapPin className="w-4 h-4 text-slate-400" />
                <span className="text-slate-400">Delhi, India</span>
              </div>
            </div>
          </div>
        </div>

        {/* Divider */}
        <div className="border-t border-slate-800 pt-6 flex flex-col md:flex-row justify-between items-center gap-4">
          <p className="text-xs text-slate-500">
            © {new Date().getFullYear()} PostureAnalyzer. All rights reserved.
          </p>

          <div className="flex gap-6 text-xs">
            {['Terms','Privacy','Cookies'].map((item) => (
              <a
                key={item}
                href="/"
                className="text-slate-500 hover:text-blue-400 transition"
              >
                {item}
              </a>
            ))}
          </div>
        </div>
      </div>
    </footer>
  );
};

export default Footer;
