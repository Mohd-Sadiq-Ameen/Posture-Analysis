import React, { useState } from "react";
import { BarChart3, AlertCircle } from "lucide-react";
import toast from "react-hot-toast";
import { metricsAPI, handleAPIError } from "../services/api";
import { useBodyMetrics } from "../store/appStore";

const BodyMetrics = () => {
  const { setBodyMetrics } = useBodyMetrics();
  const [isLoading, setIsLoading] = useState(false);
  const [result, setResult] = useState(null);
  const [formData, setFormData] = useState({
    height: "",
    weight: "",
    chest: "",
    waist: "",
    hip: "",
    age: "",
    gender: "male",
  });

  const handleInputChange = (e) => {
    const { name, value } = e.target;
    setFormData((prev) => ({ ...prev, [name]: value }));
  };

  const handleCalculate = async (e) => {
    e.preventDefault();

    // Validate all required fields are not empty
    if (
      !formData.height ||
      !formData.weight ||
      !formData.waist ||
      !formData.hip ||
      !formData.age
    ) {
      toast.error("Please fill in all required fields");
      return;
    }

    // Convert to numbers
    const heightNum = parseFloat(formData.height);
    const weightNum = parseFloat(formData.weight);
    const waistNum = parseFloat(formData.waist);
    const hipNum = parseFloat(formData.hip);
    const ageNum = parseInt(formData.age, 10);
    const chestNum = formData.chest ? parseFloat(formData.chest) : undefined;

    if (isNaN(heightNum) || isNaN(weightNum) || isNaN(waistNum) || isNaN(hipNum) || isNaN(ageNum)) {
      toast.error("Please enter valid numbers in all required fields");
      return;
    }

    // Basic range checks
    if (heightNum < 50 || heightNum > 300) {
      toast.error("Height must be between 50 and 300 cm");
      return;
    }
    if (weightNum < 10 || weightNum > 500) {
      toast.error("Weight must be between 10 and 500 kg");
      return;
    }
    if (waistNum <= 0 || hipNum <= 0) {
      toast.error("Waist and hip must be greater than 0");
      return;
    }
    if (ageNum < 1 || ageNum > 120) {
      toast.error("Age must be between 1 and 120");
      return;
    }

    const data = {
      height: heightNum,
      weight: weightNum,
      waist: waistNum,
      hip: hipNum,
      age: ageNum,
      gender: formData.gender,
    };
    if (chestNum && !isNaN(chestNum)) {
      data.chest = chestNum;
    }

    console.log("📤 Sending metrics data:", data);

    setIsLoading(true);
    try {
      const apiResult = await metricsAPI.calculate(data);
      setResult(apiResult);
      setBodyMetrics(data);
      toast.success("Metrics calculated successfully!");
    } catch (error) {
      console.error("❌ Backend error details:", error.response?.data);
      // Show the exact error message from the backend
      const serverMsg = error.response?.data?.error;
      if (serverMsg) {
        toast.error(serverMsg);
      } else {
        toast.error(handleAPIError(error));
      }
    } finally {
      setIsLoading(false);
    }
  };

  const getBMIColor = (bmi) => {
    if (bmi < 18.5) return "text-blue-600";
    if (bmi < 25) return "text-green-600";
    if (bmi < 30) return "text-orange-600";
    return "text-red-600";
  };

  return (
    <div className="space-y-6">
      <div className="mb-8">
        <h1 className="text-4xl font-bold text-slate-900 mb-2">Body Metrics</h1>
        <p className="text-slate-600">
          Calculate your BMI, body composition, and health indicators
        </p>
      </div>

      <div className="grid grid-cols-1 lg:grid-cols-3 gap-8">
        {/* Form */}
        <div className="lg:col-span-1 bg-white rounded-2xl p-8 shadow-sm">
          <h2 className="text-xl font-bold text-slate-900 mb-6">Your Measurements</h2>

          <form onSubmit={handleCalculate} className="space-y-4">
            <div>
              <label className="block text-sm font-semibold text-slate-900 mb-2">Height (cm) *</label>
              <input
                type="number"
                step="0.1"
                name="height"
                value={formData.height}
                onChange={handleInputChange}
                placeholder="170"
                className="w-full px-4 py-2 border border-slate-300 rounded-lg focus:outline-none focus:ring-2 focus:ring-blue-500"
              />
            </div>

            <div>
              <label className="block text-sm font-semibold text-slate-900 mb-2">Weight (kg) *</label>
              <input
                type="number"
                step="0.1"
                name="weight"
                value={formData.weight}
                onChange={handleInputChange}
                placeholder="70"
                className="w-full px-4 py-2 border border-slate-300 rounded-lg focus:outline-none focus:ring-2 focus:ring-blue-500"
              />
            </div>

            <div>
              <label className="block text-sm font-semibold text-slate-900 mb-2">Chest (cm)</label>
              <input
                type="number"
                step="0.1"
                name="chest"
                value={formData.chest}
                onChange={handleInputChange}
                placeholder="95 (optional)"
                className="w-full px-4 py-2 border border-slate-300 rounded-lg focus:outline-none focus:ring-2 focus:ring-blue-500"
              />
            </div>

            <div>
              <label className="block text-sm font-semibold text-slate-900 mb-2">Waist (cm) *</label>
              <input
                type="number"
                step="0.1"
                name="waist"
                value={formData.waist}
                onChange={handleInputChange}
                placeholder="80"
                className="w-full px-4 py-2 border border-slate-300 rounded-lg focus:outline-none focus:ring-2 focus:ring-blue-500"
              />
            </div>

            <div>
              <label className="block text-sm font-semibold text-slate-900 mb-2">Hip (cm) *</label>
              <input
                type="number"
                step="0.1"
                name="hip"
                value={formData.hip}
                onChange={handleInputChange}
                placeholder="95"
                className="w-full px-4 py-2 border border-slate-300 rounded-lg focus:outline-none focus:ring-2 focus:ring-blue-500"
              />
            </div>

            <div>
              <label className="block text-sm font-semibold text-slate-900 mb-2">Age *</label>
              <input
                type="number"
                step="1"
                name="age"
                value={formData.age}
                onChange={handleInputChange}
                placeholder="30"
                className="w-full px-4 py-2 border border-slate-300 rounded-lg focus:outline-none focus:ring-2 focus:ring-blue-500"
              />
            </div>

            <div>
              <label className="block text-sm font-semibold text-slate-900 mb-2">Gender *</label>
              <select
                name="gender"
                value={formData.gender}
                onChange={handleInputChange}
                className="w-full px-4 py-2 border border-slate-300 rounded-lg focus:outline-none focus:ring-2 focus:ring-blue-500"
              >
                <option value="male">Male</option>
                <option value="female">Female</option>
              </select>
            </div>

            <button
              type="submit"
              disabled={isLoading}
              className={`w-full py-3 rounded-lg font-bold flex items-center justify-center gap-2 transition-all ${
                isLoading
                  ? "bg-slate-300 text-slate-500 cursor-not-allowed"
                  : "bg-blue-600 text-white hover:bg-blue-700"
              }`}
            >
              <BarChart3 className="w-5 h-5" />
              {isLoading ? "Calculating..." : "Calculate Metrics"}
            </button>
          </form>

          <p className="text-xs text-slate-500 mt-4">* Required fields</p>
        </div>

        {/* Results */}
        <div className="lg:col-span-2 space-y-6">
          {result ? (
            <>
              {/* BMI Card */}
              {result.metrics?.calculated?.bmi && (
                <div className="bg-white rounded-2xl p-8 shadow-sm">
                  <h3 className="text-lg font-bold text-slate-900 mb-4">BMI Analysis</h3>
                  <div className="grid grid-cols-2 gap-4">
                    <div className="text-center p-4 bg-slate-50 rounded-lg">
                      <p className="text-sm text-slate-600 mb-2">BMI Value</p>
                      <p className={`text-4xl font-bold ${getBMIColor(result.metrics.calculated.bmi.value)}`}>
                        {result.metrics.calculated.bmi.value}
                      </p>
                    </div>
                    <div className="text-center p-4 bg-slate-50 rounded-lg">
                      <p className="text-sm text-slate-600 mb-2">Category</p>
                      <p className="text-lg font-bold text-slate-900">
                        {result.metrics.calculated.bmi.category}
                      </p>
                    </div>
                  </div>
                  {result.metrics.calculated.bmi.health_status && (
                    <div className="mt-4 p-3 bg-blue-50 border border-blue-200 rounded-lg">
                      <p className="text-sm text-blue-900">
                        <strong>Status:</strong> {result.metrics.calculated.bmi.health_status.recommendation}
                      </p>
                    </div>
                  )}
                </div>
              )}

              {/* Body Composition */}
              {result.metrics?.calculated?.body_fat && (
                <div className="bg-white rounded-2xl p-8 shadow-sm">
                  <h3 className="text-lg font-bold text-slate-900 mb-4">Body Composition</h3>
                  <div className="grid grid-cols-3 gap-3 text-center">
                    <div className="p-3 bg-slate-50 rounded-lg">
                      <p className="text-xs text-slate-600">Body Fat</p>
                      <p className="text-xl font-bold text-red-600">{result.metrics.calculated.body_fat.percentage}%</p>
                    </div>
                    <div className="p-3 bg-slate-50 rounded-lg">
                      <p className="text-xs text-slate-600">Fat Mass</p>
                      <p className="text-xl font-bold text-orange-600">{result.metrics.calculated.body_fat.fat_mass_kg}kg</p>
                    </div>
                    <div className="p-3 bg-slate-50 rounded-lg">
                      <p className="text-xs text-slate-600">Lean Mass</p>
                      <p className="text-xl font-bold text-green-600">{result.metrics.calculated.body_fat.lean_mass_kg}kg</p>
                    </div>
                  </div>
                </div>
              )}

              {/* WHR */}
              {result.metrics?.calculated?.whr && (
                <div className="bg-white rounded-2xl p-8 shadow-sm">
                  <h3 className="text-lg font-bold text-slate-900 mb-4">Waist-to-Hip Ratio</h3>
                  <div className="grid grid-cols-2 gap-4">
                    <div className="text-center p-4 bg-slate-50 rounded-lg">
                      <p className="text-sm text-slate-600 mb-2">WHR Value</p>
                      <p className="text-3xl font-bold text-blue-600">{result.metrics.calculated.whr.value}</p>
                    </div>
                    <div className="text-center p-4 bg-slate-50 rounded-lg">
                      <p className="text-sm text-slate-600 mb-2">Risk Level</p>
                      <p className="text-lg font-bold text-slate-900">{result.metrics.calculated.whr.category}</p>
                    </div>
                  </div>
                </div>
              )}

              {/* Health Risks */}
              {result.metrics?.calculated?.health_risks && (
                <div className="bg-white rounded-2xl p-8 shadow-sm">
                  <h3 className="text-lg font-bold text-slate-900 mb-4 flex items-center gap-2">
                    <AlertCircle className="w-5 h-5" />
                    Health Risk Assessment
                  </h3>
                  <div className="space-y-3">
                    <div className="flex justify-between items-center p-3 bg-blue-50 rounded-lg">
                      <span className="text-sm font-medium text-slate-700">Cardiovascular</span>
                      <span className="px-3 py-1 bg-blue-200 text-blue-900 rounded-full text-xs font-semibold">
                        {result.metrics.calculated.health_risks.cardiovascular}
                      </span>
                    </div>
                    <div className="flex justify-between items-center p-3 bg-purple-50 rounded-lg">
                      <span className="text-sm font-medium text-slate-700">Metabolic</span>
                      <span className="px-3 py-1 bg-purple-200 text-purple-900 rounded-full text-xs font-semibold">
                        {result.metrics.calculated.health_risks.metabolic}
                      </span>
                    </div>
                  </div>
                </div>
              )}
            </>
          ) : (
            <div className="bg-white rounded-2xl p-8 shadow-sm h-96 flex items-center justify-center text-center text-slate-500">
              <div>
                <BarChart3 className="w-12 h-12 mx-auto mb-4 opacity-50" />
                <p className="text-sm">Fill in your measurements and click Calculate to see results</p>
              </div>
            </div>
          )}
        </div>
      </div>
    </div>
  );
};

export default BodyMetrics;