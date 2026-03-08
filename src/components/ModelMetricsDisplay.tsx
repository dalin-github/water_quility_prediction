import * as React from 'react';
import { Card } from './ui/card';
import { ModelMetrics } from '../types/water-quality';
import {
  BarChart,
  Bar,
  XAxis,
  YAxis,
  Tooltip,
  ResponsiveContainer,
} from 'recharts';

interface ModelMetricsDisplayProps {
  metrics: ModelMetrics;
}

export function ModelMetricsDisplay({ metrics }: ModelMetricsDisplayProps) {
  const data = [
    { name: 'Accuracy', value: metrics.accuracy },
    { name: 'F1 Score', value: metrics.f1Score },
    { name: 'ROC AUC', value: metrics.rocAuc },
    { name: 'CV F1', value: metrics.cvF1Score },
    { name: 'Precision', value: metrics.precision },
    { name: 'Recall', value: metrics.recall },
  ];

  return (
    <Card className="p-4">
      <h2 className="text-lg font-semibold mb-4">Model Performance Metrics</h2>
      <ResponsiveContainer width="100%" height={250}>
        <BarChart data={data}>
          <XAxis dataKey="name" />
          <YAxis domain={[0, 1]} />
          <Tooltip />
          <Bar dataKey="value" fill="#2563eb" />
        </BarChart>
      </ResponsiveContainer>
    </Card>
  );
}
