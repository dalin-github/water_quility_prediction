import * as React from 'react';
import { Dashboard } from './components/Dashboard';
import './index.css'; // global styles (tailwind, fonts, theme)

function App() {
  return (
    <div className="min-h-screen bg-gray-50">
      <header className="p-4 bg-blue-600 text-white shadow-md">
        <h1 className="text-xl font-bold">💧 Water Quality Prediction Dashboard</h1>
        <p className="text-sm">Bilingual (Khmer + English) UI with ML-powered insights</p>
      </header>

      <main className="p-6">
        <Dashboard />
      </main>
    </div>
  );
}

export default App;
