import React from 'react';
import { useLocation, useNavigate } from 'react-router-dom';
import { CheckCircle, AlertTriangle, ArrowLeft } from 'lucide-react';

const Results = () => {
  const location = useLocation();
  const navigate = useNavigate();
  const { analysisResult } = location.state || {};

  if (!analysisResult) {
    return (
      <div className="min-h-screen bg-gradient-to-br from-blue-50 to-indigo-100 flex items-center justify-center p-4">
        <div className="bg-white rounded-2xl shadow-xl p-8 text-center max-w-md">
          <AlertTriangle className="w-16 h-16 text-yellow-500 mx-auto mb-4" />
          <h2 className="text-2xl font-bold mb-2">No Analysis Data</h2>
          <p className="text-gray-600 mb-6">Please complete a posture analysis first.</p>
          <button
            onClick={() => navigate('/analysis')}
            className="bg-blue-600 text-white px-6 py-2 rounded-lg hover:bg-blue-700 transition"
          >
            Go to Analysis
          </button>
        </div>
      </div>
    );
  }

  const alignmentScore = analysisResult.posture_metrics?.metrics?.alignment?.overall_alignment_score || 0;
  const riskScore = analysisResult.risk_factors?.overall_risk_score || 0;

  return (
    <div className="min-h-screen bg-gradient-to-br from-blue-50 to-indigo-100 py-12 px-4">
      <div className="max-w-4xl mx-auto">
        <button
          onClick={() => navigate('/analysis')}
          className="flex items-center gap-2 text-gray-600 hover:text-gray-900 mb-6"
        >
          <ArrowLeft className="w-5 h-5" /> Back to Analysis
        </button>

        <div className="bg-white rounded-2xl shadow-xl p-8 mb-6">
          <div className="flex items-center justify-between mb-6">
            <h1 className="text-3xl font-bold text-gray-800">Posture Analysis Results</h1>
            <CheckCircle className="w-12 h-12 text-green-500" />
          </div>

          {/* Scores */}
          <div className="grid md:grid-cols-2 gap-6 mb-8">
            <div className="bg-gray-50 rounded-xl p-5">
              <h3 className="font-semibold text-gray-700 mb-3">Overall Alignment</h3>
              <div className="text-3xl font-bold text-blue-600">{alignmentScore}%</div>
              <div className="w-full bg-gray-200 rounded-full h-2 mt-3">
                <div
                  className="bg-blue-600 h-2 rounded-full"
                  style={{ width: `${alignmentScore}%` }}
                />
              </div>
            </div>

            <div className="bg-gray-50 rounded-xl p-5">
              <h3 className="font-semibold text-gray-700 mb-3">Risk Score</h3>
              <div className="text-3xl font-bold text-orange-500">{riskScore}%</div>
              <p className="text-sm text-gray-500 mt-2">
                {riskScore > 60
                  ? 'High risk – consult a professional'
                  : riskScore > 30
                  ? 'Moderate risk – consider improvements'
                  : 'Low risk – keep it up!'}
              </p>
            </div>
          </div>

          {/* Deviations */}
          <div className="mb-8">
            <h2 className="text-xl font-bold text-gray-800 mb-4">Detected Deviations</h2>
            {analysisResult.deviations?.detected?.length > 0 ? (
              <div className="space-y-3">
                {analysisResult.deviations.detected.map((dev, idx) => (
                  <div key={idx} className="border-l-4 border-yellow-400 bg-yellow-50 p-4 rounded-r-lg">
                    <h3 className="font-semibold text-gray-800">
                      {dev.type.replace(/_/g, ' ').toUpperCase()}
                    </h3>
                    <p className="text-gray-600 text-sm">{dev.description}</p>
                    <p className="text-red-600 text-xs mt-1">⚠️ {dev.risk}</p>
                  </div>
                ))}
              </div>
            ) : (
              <p className="text-gray-500">No major deviations detected.</p>
            )}
          </div>

          {/* Biomechanical Analysis */}
          {analysisResult.biomechanical_analysis?.detected_conditions?.length > 0 && (
            <div className="mb-8">
              <h2 className="text-xl font-bold text-gray-800 mb-4">Biomechanical Conditions</h2>
              <div className="space-y-3">
                {analysisResult.biomechanical_analysis.detected_conditions.map((cond, idx) => (
                  <div key={idx} className="border-l-4 border-indigo-400 bg-indigo-50 p-4 rounded-r-lg">
                    <h3 className="font-semibold text-indigo-800">
                      {cond.body_part?.toUpperCase()} – {cond.condition}
                    </h3>
                    <p className="text-gray-600 text-sm">{cond.details}</p>
                    <span className="inline-block mt-1 text-xs px-2 py-0.5 bg-indigo-200 rounded-full text-indigo-900">
                      Severity: {cond.severity}
                    </span>
                  </div>
                ))}
                {analysisResult.biomechanical_analysis.chain_effects?.length > 0 && (
                  <div className="mt-4 p-4 bg-amber-50 border border-amber-200 rounded-lg">
                    <h3 className="font-semibold text-amber-800 text-sm">Postural Chain Effects</h3>
                    <ul className="list-disc list-inside text-xs text-amber-800 mt-2 space-y-1">
                      {analysisResult.biomechanical_analysis.chain_effects.map((effect, i) => (
                        <li key={i}>{effect}</li>
                      ))}
                    </ul>
                  </div>
                )}
              </div>
            </div>
          )}

          {/* Corrections */}
          <div>
            <h2 className="text-xl font-bold text-gray-800 mb-4">Recommended Corrections</h2>
            {analysisResult.corrections?.exercises?.length > 0 ? (
              <div className="grid md:grid-cols-2 gap-4">
                {analysisResult.corrections.exercises.map((ex, idx) => (
                  <div key={idx} className="bg-blue-50 p-4 rounded-lg">
                    <h3 className="font-semibold text-blue-800">{ex.name}</h3>
                    <p className="text-sm text-gray-600 mt-1">{ex.description}</p>
                    <div className="mt-2 text-xs text-gray-500">
                      <span className="font-medium">Sets/Reps:</span> {ex.sets_reps || 'N/A'}
                    </div>
                  </div>
                ))}
              </div>
            ) : (
              <p className="text-gray-500">No specific corrections available.</p>
            )}
          </div>
        </div>
      </div>
    </div>
  );
};

export default Results;