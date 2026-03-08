import * as React from 'react';
import { cn } from '../../utils/cn';

export interface SliderProps extends React.InputHTMLAttributes<HTMLInputElement> {
  min?: number;
  max?: number;
  step?: number;
}

export const Slider = React.forwardRef<HTMLInputElement, SliderProps>(
  ({ className, min = 0, max = 100, step = 1, ...props }, ref) => {
    return (
      <input
        type="range"
        ref={ref}
        min={min}
        max={max}
        step={step}
        className={cn(
          'w-full cursor-pointer appearance-none rounded-lg bg-gray-200 accent-blue-600',
          className
        )}
        {...props}
      />
    );
  }
);

Slider.displayName = 'Slider';
