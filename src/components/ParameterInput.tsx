import * as React from 'react';
import { WaterParameters } from '../types/water-quality';
import { Input } from './ui/input';
import { Label } from './ui/label';
import { Slider } from './ui/slider';
import { Card } from './ui/card';

interface ParameterInputProps {
  values: WaterParameters;
  onChange: (field: keyof WaterParameters, value: number) => void;
}

export function ParameterInput({ values, onChange }: ParameterInputProps) {
  const fields: { key: keyof WaterParameters; label: string; min: number; max: number; step: number }[] = [
    { key: 'ph', label: 'pH', min: 0, max: 14, step: 0.1 },
    { key: 'hardness', label: 'Hardness (mg/L)', min: 0, max: 500, step: 10 },
    { key: 'solids', label: 'Solids (ppm)', min: 0, max: 5000, step: 50 },
    { key: 'chloramines', label: 'Chloramines (mg/L)', min: 0, max: 10, step: 0.1 },
    { key: 'sulfate', label: 'Sulfate (mg/L)', min: 0, max: 500, step: 10 },
    { key: 'conductivity', label: 'Conductivity (µS/cm)', min: 0, max: 2000, step: 50 },
    { key: 'organicCarbon', label: 'Organic Carbon (mg/L)', min: 0, max: 50, step: 1 },
    { key: 'trihalomethanes', label: 'Trihalomethanes (µg/L)', min: 0, max: 500, step: 10 },
    { key: 'turbidity', label: 'Turbidity (NTU)', min: 0, max: 20, step: 0.5 },
  ];

  return (
    <Card className="p-4 space-y-4">
      <h2 className="text-lg font-semibold">Enter Water Parameters</h2>
      {fields.map((field) => (
        <div key={field.key} className="space-y-1">
          <Label htmlFor={field.key}>{field.label}</Label>
          <div className="flex items-center gap-2">
            <Input
              id={field.key}
              type="number"
              value={values[field.key]}
              onChange={(e) => onChange(field.key, parseFloat(e.target.value))}
              className="w-24"
            />
            <Slider
              min={field.min}
              max={field.max}
              step={field.step}
              value={values[field.key]}
              onChange={(e) => onChange(field.key, parseFloat(e.target.value))}
            />
          </div>
        </div>
      ))}
    </Card>
  );
}
