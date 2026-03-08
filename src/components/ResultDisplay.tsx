import * as React from 'react';
import { PredictionResult, Recommendation } from '../types/water-quality';
import { Badge } from './ui/badge';
import { Progress } from './ui/progress';
import { Card } from './ui/card';

interface ResultDisplayProps {
  result: PredictionResult;
  recommendations: Recommendation[];
}

export function ResultDisplay({ result, recommendations }: ResultDisplayProps) {
  return (
    <div className="space-y-4">
      {/* Prediction Summary */}
      <Card className="p-4">
        <h2 className="text-lg font-semibold mb-2">Prediction Result</h2>
        <div className="flex items-center gap-2">
          <Badge
            variant={
              result.riskLevel === 'safe'
                ? 'success'
                : result.riskLevel === 'borderline'
                ? 'warning'
                : 'destructive'
            }
          >
            {result.riskLevel.toUpperCase()}
          </Badge>
          <span className="text-sm text-gray-600">
            Confidence: {(result.confidence * 100).toFixed(1)}%
          </span>
        </div>
        <Progress value={result.confidence * 100} className="mt-2" />
      </Card>

      {/* Recommendations */}
      <Card className="p-4">
        <h2 className="text-lg font-semibold mb-2">Recommendations</h2>
        <ul className="space-y-2">
          {recommendations.map((rec) => (
            <li key={rec.id} className="border-b pb-2 last:border-b-0">
              <p className="font-medium">{rec.action.en}</p>
              <p className="text-sm text-gray-600">{rec.reason.en}</p>
              <span className="text-xs text-gray-500">
                Priority: {rec.priority} | Effectiveness: {(rec.effectiveness * 100).toFixed(0)}%
              </span>
            </li>
          ))}
        </ul>
      </Card>
    </div>
  );
}
