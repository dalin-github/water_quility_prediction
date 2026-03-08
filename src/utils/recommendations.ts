import { Recommendation, PredictionResult } from '../types/water-quality';

export function generateRecommendations(result: PredictionResult): Recommendation[] {
  if (result.riskLevel === 'safe') {
    return [
      {
        id: 'maintain',
        action: { en: 'Maintain current water treatment', km: 'រក្សាការព្យាបាលទឹកបច្ចុប្បន្ន' },
        reason: { en: 'Water meets safety standards', km: 'ទឹកមានសុវត្ថិភាពតាមស្តង់ដារ' },
        priority: 'low',
        effectiveness: 0.9,
        cost: 'low',
      },
    ];
  }

  if (result.riskLevel === 'borderline') {
    return [
      {
        id: 'filter',
        action: { en: 'Install activated carbon filter', km: 'ដំឡើងតម្រងកាបូន' },
        reason: { en: 'Helps reduce organic contaminants', km: 'ជួយកាត់បន្ថយសារធាតុអុីនសរី' },
        priority: 'medium',
        effectiveness: 0.7,
        cost: 'medium',
      },
    ];
  }

  return [
    {
      id: 'boil',
      action: { en: 'Boil water before use', km: 'រំងាស់ទឹកមុនប្រើ' },
      reason: { en: 'Kills harmful microorganisms', km: 'សម្លាប់មីក្រូអ័រហ្គានិចដែលមានគ្រោះថ្នាក់' },
      priority: 'high',
      effectiveness: 0.8,
      cost: 'low',
    },
    {
      id: 'treatment',
      action: { en: 'Consider advanced treatment', km: 'ពិចារណាការព្យាបាលកម្រិតខ្ពស់' },
      reason: { en: 'Water quality is unsafe', km: 'គុណភាពទឹកគ្មានសុវត្ថិភាព' },
      priority: 'high',
      effectiveness: 0.9,
      cost: 'high',
    },
  ];
}
