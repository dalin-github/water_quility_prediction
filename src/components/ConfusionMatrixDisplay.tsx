import * as React from 'react';
import { Card } from './ui/card';
import { ConfusionMatrix } from '../types/water-quality';

interface ConfusionMatrixDisplayProps {
  matrix: ConfusionMatrix;
}

export function ConfusionMatrixDisplay({ matrix }: ConfusionMatrixDisplayProps) {
  return (
    <Card className="p-4">
      <h2 className="text-lg font-semibold mb-4">Confusion Matrix</h2>
      <table className="w-full border-collapse text-sm">
        <thead>
          <tr>
            <th className="border px-4 py-2 text-left"> </th>
            <th className="border px-4 py-2 text-center">Predicted Safe</th>
            <th className="border px-4 py-2 text-center">Predicted Unsafe</th>
          </tr>
        </thead>
        <tbody>
          <tr>
            <td className="border px-4 py-2 font-medium">Actual Safe</td>
            <td className="border px-4 py-2 text-center">{matrix.truePositive}</td>
            <td className="border px-4 py-2 text-center">{matrix.falseNegative}</td>
          </tr>
          <tr>
            <td className="border px-4 py-2 font-medium">Actual Unsafe</td>
            <td className="border px-4 py-2 text-center">{matrix.falsePositive}</td>
            <td className="border px-4 py-2 text-center">{matrix.trueNegative}</td>
          </tr>
        </tbody>
      </table>
    </Card>
  );
}
