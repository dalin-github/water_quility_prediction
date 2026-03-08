// Core water parameters
export interface WaterParameters {
  ph: number;
  hardness: number;
  solids: number;
  chloramines: number;
  sulfate: number;
  conductivity: number;
  organicCarbon: number;
  trihalomethanes: number;
  turbidity: number;
}

// Prediction result
export interface PredictionResult {
  isSafe: boolean;
  confidence: number; // 0–1
  qualityIndex: number; // 0–1
  riskLevel: 'safe' | 'borderline' | 'unsafe';
}

// Recommendation structure
export interface Recommendation {
  id: string;
  action: { en: string; km: string };
  reason: { en: string; km: string };
  priority: 'low' | 'medium' | 'high';
  effectiveness: number; // 0–1
  cost: 'low' | 'medium' | 'high';
}

// Model performance metrics
export interface ModelMetrics {
  accuracy: number;
  f1Score: number;
  rocAuc: number;
  cvF1Score: number;
  precision: number;
  recall: number;
}

// Feature importance (SHAP values)
export interface FeatureImportance {
  feature: string;
  shapValue: number;
  impact: 'positive' | 'negative' | 'neutral';
}

// Confusion matrix
export interface ConfusionMatrix {
  truePositive: number;
  trueNegative: number;
  falsePositive: number;
  falseNegative: number;
}
