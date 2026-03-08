import * as React from 'react';
import { Card } from './ui/card';
import { FeatureImportance } from '../types/water-quality';
import {
  BarChart,
  Bar,
  XAxis,
  YAxis,
  Tooltip,
  ResponsiveContainer,
} from 'recharts';

interface FeatureExplanationProps {
  features: FeatureImportance[];
}

export function FeatureExplanation({ features }: FeatureExplanationProps) {
  const data = features.map((f) => ({
    name: f.feature,
    value: f.shapValue,
    impact: f.impact,
  }));

  return (
    <Card className="p-4">
      <h2 className="text-lg font-semibold mb-4">Feature Importance (SHAP Values)</h2>
      <ResponsiveContainer width="100%" height={250}>
        <BarChart data={data}>
          <XAxis dataKey="name" />
          <YAxis />
          <Tooltip />
          <Bar
            dataKey="value"
            fill="#2563eb"
            label={{ position: 'top' }}
          />
        </BarChart>
      </ResponsiveContainer>
      <div className="mt-4 space-y-1">
        {features.map((f) => (
          <p key={f.feature} className="text-sm text-gray-700">
            <span className="font-medium">{f.feature}:</span> Impact is {f.impact} with SHAP value {f.shapValue.toFixed(3)}
          </p>
        ))}
      </div>
    </Card>
  );
}
