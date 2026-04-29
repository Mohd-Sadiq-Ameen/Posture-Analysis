import React, { useState, useRef } from 'react';
import { useNavigate } from 'react-router-dom';
import { Upload, Camera, AlertCircle, CheckCircle, Loader } from 'lucide-react';
import toast from 'react-hot-toast';
import { postureAPI, handleAPIError, uploadFile } from '../services/api';
import { useAppStore } from '../store/appStore';

const Analysis = () => {
  const navigate = useNavigate();
  const [image, setImage] = useState(null);
  const [preview, setPreview] = useState(null);
  const [isLoading, setIsLoading] = useState(false);
  const [analysisResult, setAnalysisResult] = useState(null);
  const fileInputRef = useRef(null);
  const setCurrentAnalysis = useAppStore(state => state.setCurrentAnalysis);

  const handleFileSelect = async (file) => {
    try {
      const validatedFile = await uploadFile(file);
      setImage(validatedFile);

      const reader = new FileReader();
      reader.onload = (e) => setPreview(e.target.result);
      reader.readAsDataURL(validatedFile);

      toast.success('Image ready for analysis');
    } catch (error) {
      toast.error(error.message);
    }
  };

  const handleDragOver = (e) => {
    e.preventDefault();
    e.stopPropagation();
  };

  const handleDrop = (e) => {
    e.preventDefault();
    e.stopPropagation();
    if (e.dataTransfer.files.length) handleFileSelect(e.dataTransfer.files[0]);
  };

  const handleAnalyze = async () => {
    if (!image) {
      toast.error('Please select an image first');
      return;
    }

    setIsLoading(true);
    try {
      const result = await postureAPI.analyze(image);
      setAnalysisResult(result);
      setCurrentAnalysis(result);
      toast.success('Analysis completed successfully!');
    } catch (error) {
      const errorMsg = handleAPIError(error);
      toast.error(errorMsg);
    } finally {
      setIsLoading(false);
    }
  };

  const handleViewFullReport = () => {
    if (analysisResult) {
      navigate('/results/current', { state: { analysisResult } });
    }
  };

  return (
    <div className="space-y-6">
      <div className="mb-8">
        <h1 className="text-4xl font-bold text-slate-900 mb-2">Posture Analysis</h1>
        <p className="text-slate-600">Upload a photo to get detailed posture insights and recommendations</p>
      </div>

      <div className="grid grid-cols-1 md:grid-cols-2 gap-8">
        {/* Upload Section */}
        <div className="bg-white rounded-2xl p-8 shadow-sm">
          <h2 className="text-xl font-bold text-slate-900 mb-6">Upload Photo</h2>

          <div
            onDragOver={handleDragOver}
            onDrop={handleDrop}
            onClick={() => fileInputRef.current?.click()}
            className="border-2 border-dashed border-blue-300 rounded-lg p-8 text-center cursor-pointer hover:border-blue-500 hover:bg-blue-50 transition-all group"
          >
            <input
              ref={fileInputRef}
              type="file"
              accept="image/*"
              onChange={(e) => e.target.files && handleFileSelect(e.target.files[0])}
              className="hidden"
            />

            {preview ? (
              <div className="space-y-4">
                <img src={preview} alt="Preview" className="w-full h-64 object-cover rounded-lg" />
                <button
                  onClick={(e) => {
                    e.stopPropagation();
                    fileInputRef.current?.click();
                  }}
                  className="text-blue-600 hover:text-blue-700 font-medium text-sm"
                >
                  Change Image
                </button>
              </div>
            ) : (
              <div className="space-y-4">
                <div className="flex justify-center">
                  <div className="p-4 bg-blue-100 rounded-full group-hover:bg-blue-200 transition-colors">
                    <Upload className="w-8 h-8 text-blue-600" />
                  </div>
                </div>
                <div>
                  <p className="font-semibold text-slate-900">Drag and drop your image</p>
                  <p className="text-sm text-slate-600">or click to browse (JPG, PNG, GIF)</p>
                </div>
                <p className="text-xs text-slate-500">Max file size: 10MB</p>
              </div>
            )}
          </div>

          <div className="mt-6 p-4 bg-blue-50 rounded-lg border border-blue-200">
            <h3 className="font-semibold text-blue-900 mb-2 flex items-center gap-2">
              <Camera className="w-4 h-4" />
              Tips for Best Results
            </h3>
            <ul className="text-sm text-blue-800 space-y-1">
              <li>✓ Stand upright in good lighting</li>
              <li>✓ Full body visible in frame</li>
              <li>✓ Wear fitted clothing</li>
              <li>✓ Stand straight for best analysis</li>
            </ul>
          </div>

          <button
            onClick={handleAnalyze}
            disabled={!image || isLoading}
            className={`w-full mt-6 py-3 rounded-lg font-bold flex items-center justify-center gap-2 transition-all ${
              isLoading
                ? 'bg-slate-300 text-slate-500 cursor-not-allowed'
                : image
                ? 'bg-blue-600 text-white hover:bg-blue-700'
                : 'bg-slate-200 text-slate-400 cursor-not-allowed'
            }`}
          >
            {isLoading ? (
              <>
                <Loader className="w-5 h-5 animate-spin" />
                Analyzing...
              </>
            ) : (
              <>
                <Camera className="w-5 h-5" />
                Analyze Posture
              </>
            )}
          </button>
        </div>

        {/* Results Section */}
        <div className="bg-white rounded-2xl p-8 shadow-sm">
          <h2 className="text-xl font-bold text-slate-900 mb-6">Analysis Results</h2>

          {analysisResult ? (
            <div className="space-y-4">
              <div className="p-4 bg-green-50 border border-green-200 rounded-lg flex items-start gap-3">
                <CheckCircle className="w-5 h-5 text-green-600 flex-shrink-0 mt-0.5" />
                <div>
                  <h3 className="font-semibold text-green-900">Analysis Complete</h3>
                  <p className="text-sm text-green-800">
                    High confidence analysis (
                    {(analysisResult.posture_metrics?.confidence * 100).toFixed(1)}%)
                  </p>
                </div>
              </div>

              <div className="space-y-3">
                <h3 className="font-semibold text-slate-900">Key Metrics</h3>
                {analysisResult.posture_metrics?.metrics && (
                  <div className="grid grid-cols-2 gap-3">
                    <div className="p-3 bg-slate-50 rounded-lg">
                      <p className="text-xs text-slate-600">Alignment Score</p>
                      <p className="text-lg font-bold text-blue-600">
                        {analysisResult.posture_metrics.metrics.alignment?.overall_alignment_score || 'N/A'}%
                      </p>
                    </div>
                    <div className="p-3 bg-slate-50 rounded-lg">
                      <p className="text-xs text-slate-600">Symmetry Score</p>
                      <p className="text-lg font-bold text-blue-600">
                        {analysisResult.posture_metrics.metrics.symmetry?.overall || 'N/A'}%
                      </p>
                    </div>
                  </div>
                )}
              </div>

              {analysisResult.deviations?.detected?.length > 0 ? (
                <div className="space-y-3">
                  <h3 className="font-semibold text-slate-900">Detected Issues</h3>
                  {analysisResult.deviations.detected.map((deviation, idx) => (
                    <div key={idx} className="p-3 bg-amber-50 border border-amber-200 rounded-lg">
                      <p className="font-medium text-amber-900 text-sm capitalize">
                        {deviation.type.replace(/_/g, ' ')}
                      </p>
                      <p className="text-xs text-amber-700">{deviation.description}</p>
                    </div>
                  ))}
                </div>
              ) : (
                <div className="p-4 bg-green-50 border border-green-200 rounded-lg text-center">
                  <CheckCircle className="w-6 h-6 text-green-600 mx-auto mb-2" />
                  <p className="text-sm font-medium text-green-900">Great posture! No major issues detected.</p>
                </div>
              )}

              {analysisResult.biomechanical_analysis?.detected_conditions?.length > 0 && (
                <div className="space-y-3 mt-2">
                  <h3 className="font-semibold text-slate-900">Biomechanical Conditions</h3>
                  {analysisResult.biomechanical_analysis.detected_conditions.map((cond, idx) => (
                    <div key={idx} className="p-3 bg-indigo-50 border border-indigo-200 rounded-lg">
                      <p className="font-medium text-indigo-900">
                        {cond.body_part?.toUpperCase()} – {cond.condition}
                      </p>
                      <p className="text-xs text-indigo-700">{cond.details}</p>
                      <span className="inline-block mt-1 text-xs px-2 py-0.5 bg-indigo-200 rounded-full text-indigo-900">
                        Severity: {cond.severity}
                      </span>
                    </div>
                  ))}
                  {analysisResult.biomechanical_analysis.chain_effects?.length > 0 && (
                    <div className="p-3 bg-amber-50 border border-amber-200 rounded-lg">
                      <p className="font-semibold text-amber-900 text-sm">Chain Effects</p>
                      <ul className="list-disc list-inside text-xs text-amber-800 mt-1">
                        {analysisResult.biomechanical_analysis.chain_effects.map((effect, i) => (
                          <li key={i}>{effect}</li>
                        ))}
                      </ul>
                    </div>
                  )}
                </div>
              )}

              {analysisResult.risk_factors?.posture_risks?.length > 0 && (
                <div className="p-4 bg-red-50 border border-red-200 rounded-lg">
                  <h3 className="font-semibold text-red-900 mb-2 flex items-center gap-2">
                    <AlertCircle className="w-4 h-4" />
                    Health Risks
                  </h3>
                  <div className="space-y-1 text-xs text-red-800">
                    {analysisResult.risk_factors.posture_risks.slice(0, 3).map((risk, idx) => (
                      <p key={idx}>• {risk.type}</p>
                    ))}
                  </div>
                </div>
              )}

              <button
                onClick={handleViewFullReport}
                className="w-full py-2 bg-blue-600 text-white rounded-lg font-medium hover:bg-blue-700 transition-colors text-sm mt-4"
              >
                View Full Report
              </button>
            </div>
          ) : (
            <div className="h-full flex items-center justify-center text-center text-slate-500">
              <div>
                <Camera className="w-12 h-12 mx-auto mb-4 opacity-50" />
                <p className="text-sm">Upload and analyze an image to see results</p>
              </div>
            </div>
          )}
        </div>
      </div>
    </div>
  );
};

export default Analysis;