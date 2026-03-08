import { WaterParameters, PredictionResult } from '../types/water-quality';

// Simple mock model for demo purposes
export function predictWaterQuality(params: WaterParameters): PredictionResult {
  // Example scoring logic (replace with real ML later)
  const score =
    (params.ph >= 6.5 && params.ph <= 8.5 ? 1 : 0) +
    (params.turbidity <= 5 ? 1 : 0) +
    (params.trihalomethanes <= 100 ? 1 : 0);

  const qualityIndex = score / 3;

  let riskLevel: PredictionResult['riskLevel'] = 'safe';
  if (qualityIndex < 0.5) riskLevel = 'unsafe';
  else if (qualityIndex < 0.8) riskLevel = 'borderline';

  return {
    isSafe: riskLevel === 'safe',
    confidence: qualityIndex,
    qualityIndex,
    riskLevel,
  };
}
