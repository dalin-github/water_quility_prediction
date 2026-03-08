import { WaterParameters } from '../types/water-quality';

export function explainParameter(param: keyof WaterParameters, value: number): string {
  switch (param) {
    case 'ph':
      return `pH measures acidity/alkalinity. Safe range is 6.5–8.5. Your value: ${value}`;
    case 'turbidity':
      return `Turbidity shows water clarity. Safe is ≤ 5 NTU. Your value: ${value}`;
    case 'trihalomethanes':
      return `THMs are disinfection byproducts. Safe is ≤ 100 µg/L. Your value: ${value}`;
    default:
      return `${param} value: ${value}`;
  }
}
