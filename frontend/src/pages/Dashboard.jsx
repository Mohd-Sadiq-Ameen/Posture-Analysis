import React from 'react';
import { Link } from 'react-router-dom';
import { Camera, BarChart3, Users, TrendingUp, CheckCircle, ArrowRight } from 'lucide-react';

const Dashboard = () => {
  const features = [
    {
      icon: Camera,
      title: 'Posture Analysis',
      description: 'Upload a photo to analyze posture and receive biomechanical insights',
      color: 'from-blue-500 to-blue-600'
    },
    {
      icon: BarChart3,
      title: 'Body Metrics',
      description: 'Track measurements and compute meaningful health indicators',
      color: 'from-purple-500 to-purple-600'
    },
    {
      icon: Users,
      title: 'Professional Coaches',
      description: 'Connect with certified experts for personalized guidance',
      color: 'from-green-500 to-green-600'
    },
    {
      icon: TrendingUp,
      title: 'Progress Tracking',
      description: 'Visualize improvements with structured analytics',
      color: 'from-orange-500 to-orange-600'
    }
  ];

  const stats = [
    { number: '10K+', label: 'Analyses Completed' },
    { number: '4.8★', label: 'User Rating' },
    { number: '500+', label: 'Coaches' },
    { number: '95%', label: 'Success Rate' }
  ];

  return (
    <div className="space-y-12">
      {/* Hero */}
      <div className="relative overflow-hidden bg-gradient-to-br from-blue-600 to-blue-700 rounded-3xl p-10 md:p-14 text-white shadow-xl">
        <div className="absolute inset-0 opacity-10 bg-[radial-gradient(circle_at_20%_30%,white,transparent_40%)]" />

        <div className="relative grid md:grid-cols-2 gap-10 items-center">
          <div>
            <h1 className="text-4xl md:text-5xl font-semibold leading-tight tracking-tight mb-5">
              Improve Posture with Precision AI
            </h1>
            <p className="text-blue-100 text-lg mb-8 leading-relaxed">
              Analyze, correct, and optimize posture using AI-driven insights and expert-backed recommendations.
            </p>

            <div className="flex flex-wrap gap-4">
              <Link
                to="/analysis"
                className="bg-white text-blue-600 px-6 py-3 rounded-xl font-medium shadow hover:shadow-md hover:-translate-y-0.5 transition-all inline-flex items-center gap-2"
              >
                <Camera className="w-5 h-5" /> Start Analysis
              </Link>

              <Link
                to="/coaches"
                className="border border-white/40 backdrop-blur px-6 py-3 rounded-xl font-medium hover:bg-white/10 transition-all inline-flex items-center gap-2"
              >
                <Users className="w-5 h-5" /> Find Coach
              </Link>
            </div>
          </div>

          <div className="hidden md:flex justify-center">
            <div className="bg-white/10 backdrop-blur rounded-2xl p-10 border border-white/10">
              <Camera className="w-20 h-20 mx-auto mb-4 opacity-80" />
              <p className="text-sm text-blue-100 text-center">AI Posture Detection</p>
            </div>
          </div>
        </div>
      </div>

      {/* Stats */}
      <div className="grid grid-cols-2 md:grid-cols-4 gap-5">
        {stats.map((stat, i) => (
          <div
            key={i}
            className="bg-white rounded-xl p-6 shadow-sm hover:shadow-md hover:-translate-y-1 transition-all text-center border border-slate-100"
          >
            <div className="text-3xl font-semibold text-blue-600 mb-1">{stat.number}</div>
            <div className="text-xs uppercase tracking-wide text-slate-500">{stat.label}</div>
          </div>
        ))}
      </div>

      {/* Features */}
      <div>
        <h2 className="text-2xl font-semibold text-slate-900 mb-8 tracking-tight">
          Core Features
        </h2>

        <div className="grid md:grid-cols-2 gap-6">
          {features.map((feature, idx) => {
            const Icon = feature.icon;
            return (
              <div
                key={idx}
                className="group bg-white rounded-2xl p-6 border border-slate-100 shadow-sm hover:shadow-lg hover:-translate-y-1 transition-all"
              >
                <div className={`bg-gradient-to-br ${feature.color} w-12 h-12 rounded-xl flex items-center justify-center mb-5 group-hover:scale-110 transition-transform`}>
                  <Icon className="w-6 h-6 text-white" />
                </div>

                <h3 className="text-lg font-semibold text-slate-900 mb-2">
                  {feature.title}
                </h3>

                <p className="text-sm text-slate-600 mb-4 leading-relaxed">
                  {feature.description}
                </p>

                <button className="text-blue-600 text-sm font-medium inline-flex items-center gap-2 group/btn">
                  Learn more
                  <ArrowRight className="w-4 h-4 group-hover/btn:translate-x-1 transition-transform" />
                </button>
              </div>
            );
          })}
        </div>
      </div>

      {/* Benefits */}
      <div className="bg-gradient-to-r from-slate-50 to-slate-100 rounded-3xl p-10 md:p-14 border border-slate-200">
        <h2 className="text-2xl font-semibold text-slate-900 mb-8 tracking-tight">
          Why Choose Us
        </h2>

        <div className="grid md:grid-cols-3 gap-6">
          {[
            'Accurate AI posture detection',
            'Certified coaching experts',
            'Personalized improvement plans',
            'Real-time tracking',
            'Science-backed insights',
            'Supportive ecosystem'
          ].map((item, i) => (
            <div key={i} className="flex items-start gap-3">
              <CheckCircle className="w-5 h-5 text-green-500 mt-1" />
              <span className="text-slate-700 text-sm font-medium">{item}</span>
            </div>
          ))}
        </div>
      </div>

      {/* CTA */}
      <div className="bg-gradient-to-r from-blue-600 to-purple-600 rounded-3xl p-10 md:p-14 text-white text-center shadow-lg">
        <h2 className="text-3xl font-semibold mb-4 tracking-tight">
          Start Improving Your Posture
        </h2>

        <p className="text-blue-100 mb-8 max-w-xl mx-auto">
          Use AI insights and expert guidance to systematically improve posture and overall biomechanics.
        </p>

        <Link
          to="/analysis"
          className="bg-white text-blue-600 px-8 py-3 rounded-xl font-medium hover:shadow-md hover:-translate-y-0.5 transition-all inline-flex items-center gap-2"
        >
          <Camera className="w-5 h-5" /> Start Analysis
        </Link>
      </div>
    </div>
  );
};

export default Dashboard;
