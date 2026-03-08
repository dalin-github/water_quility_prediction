import * as React from 'react';
import { WaterParameters } from '../types/water-quality';
import { Button } from './ui/button';

interface PresetScenariosProps {
  onSelect: (params: WaterParameters) => void;
}

const presets: { id: string; label: string; params: WaterParameters }[] = [
  {
    id: 'safe',
    label: '💧 Safe Water',
    params: {
      ph: 7.2,
      hardness: 120,
      solids: 300,
      chloramines: 2.5,
      sulfate: 200,
      conductivity: 400,
      organicCarbon: 10,
      trihalomethanes: 50,
      turbidity: 2,
    },
  },
  {
    id: 'borderline',
    label: '⚠️ Borderline Case',
    params: {
      ph: 6.5,
      hardness: 250,
      solids: 1500,
      chloramines: 4.0,
      sulfate: 350,
      conductivity: 800,
      organicCarbon: 20,
      trihalomethanes: 120,
      turbidity: 5,
    },
  },
  {
    id: 'unsafe',
    label: '❌ Unsafe Water',
    params: {
      ph: 5.5,
      hardness: 400,
      solids: 3000,
      chloramines: 8.0,
      sulfate: 500,
      conductivity: 1200,
      organicCarbon: 35,
      trihalomethanes: 200,
      turbidity: 10,
    },
  },
];

export function PresetScenarios({ onSelect }: PresetScenariosProps) {
  return (
    <div className="space-y-2">
      {presets.map((preset) => (
        <Button
          key={preset.id}
          variant="outline"
          onClick={() => onSelect(preset.params)}
          className="w-full justify-start"
        >
          {preset.label}
        </Button>
      ))}
    </div>
  );
}
