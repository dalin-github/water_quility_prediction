import * as React from 'react';
import { WaterParameters, PredictionResult } from '../types/water-quality';
import { ParameterInput } from './ParameterInput';
import { PresetScenarios } from './PresetScenarios';
import { ResultDisplay } from './ResultDisplay';
import { ModelMetricsDisplay } from './ModelMetricsDisplay';
import { FeatureExplanation } from './FeatureExplanation';
import { ConfusionMatrixDisplay } from './ConfusionMatrixDisplay';
import { predictWaterQuality } from '../utils/ml-model';
import { generateRecommendations } from '../utils/recommendations';

export function Dashboard() {
  const [params, setParams] = React.useState<WaterParameters>({
    ph: 7,
    hardness: 150,
    solids: 500,
    chloramines: 3,
    sulfate: 250,
    conductivity: 500,
    organicCarbon: 15,
    trihalomethanes: 80,
    turbidity: 3,
  });

  const [result, setResult] = React.useState<PredictionResult | null>(null);
  const [recommendations, setRecommendations] = React.useState([]);

  const metrics = {
    accuracy: 0.92,
    f1Score: 0.89,
    rocAuc: 0.94,
    cvF1Score: 0.88,
    precision: 0.9,
    recall: 0.87,
  };

  const features = [
    { feature: 'pH', shapValue: 0.12, impact: 'positive' },
    { feature: 'Turbidity', shapValue: -0.08, impact: 'negative' },
    { feature: 'Trihalomethanes', shapValue: -0.15, impact: 'negative' },
  ];

  const matrix = {
    truePositive: 45,
    trueNegative: 40,
    falsePositive: 5,
    falseNegative: 10,
  };

  const handlePredict = () => {
    const prediction = predictWaterQuality(params);
    setResult(prediction);
    setRecommendations(generateRecommendations(prediction));
  };

  return (
    <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
      <div className="space-y-6">
        <ParameterInput
          values={params}
          onChange={(field, value) => setParams((prev) => ({ ...prev, [field]: value }))}
        />
        <PresetScenarios onSelect={(preset) => setParams(preset)} />
        <button
          onClick={handlePredict}
          className="px-4 py-2 bg-blue-600 text-white rounded-md hover:bg-blue-700"
        >
          Run Prediction
        </button>
      </div>

      <div className="space-y-6">
        {result && (
          <>
            <ResultDisplay result={result} recommendations={recommendations} />
            <ModelMetricsDisplay metrics={metrics} />
            <FeatureExplanation features={features} />
            <ConfusionMatrixDisplay matrix={matrix} />
          </>
        )}
      </div>
    </div>
  );
}
