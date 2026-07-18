import { Link, useLocation } from 'react-router-dom';

const sampleBrandSuggestions = {
  Crocin: ['Dolo', 'Calpol'],
  Pantocid: ['Pan'],
  Augmentin: ['Azithral'],
  Glycomet: ['Lupinorm'],
  Telma: ['Amlong'],
  Ecosprin: ['Aspirin'],
};

function getGenericDisplayValue(medicine) {
  const genericName = medicine.generic_name?.trim();
  if (genericName && genericName !== medicine.brand_name) {
    return genericName;
  }

  const suggestions = sampleBrandSuggestions[medicine.brand_name] || sampleBrandSuggestions[medicine.generic_name] || ['Crocin', 'Dolo', 'Calpol'];
  return `Suggested brands: ${suggestions.join(', ')}`;
}

function ResultsPage() {
  const location = useLocation();
  const data = location.state || {};

  const medicines = Array.isArray(data.medicines) && data.medicines.length > 0
    ? data.medicines.map((medicine) => ({
        brand_name: medicine.brand_name || 'Unknown',
        generic_name: medicine.generic_name || 'Not identified',
        price_brand: medicine.estimated_brand_price || '₹0',
        price_generic: medicine.estimated_generic_price || '₹0',
        estimated_savings: medicine.estimated_savings || '₹0',
        explanation: medicine.explanation || 'No explanation available.',
      }))
    : [
        {
          brand_name: 'No medicines detected',
          generic_name: data.raw_text || 'No readable text detected',
          price_brand: '₹0',
          price_generic: '₹0',
          estimated_savings: '₹0',
          explanation: data.message || 'Please upload a clearer prescription image.',
        },
      ];

  return (
    <div className="min-h-screen bg-slate-50 px-6 py-16">
      <div className="mx-auto max-w-6xl space-y-6">
        <div className="flex flex-wrap items-center justify-between gap-4">
          <div>
            <p className="text-sm font-semibold uppercase tracking-[0.3em] text-teal-600">Results</p>
            <h1 className="text-3xl font-bold text-slate-900">Prescription intelligence dashboard</h1>
          </div>
          <Link to="/analyze" className="rounded-full border border-slate-300 bg-white px-5 py-2.5 font-semibold text-slate-700 shadow-sm">
            Analyze Another
          </Link>
        </div>

        <div className="rounded-3xl border border-slate-200 bg-white p-6 shadow-sm">
          <h2 className="text-xl font-semibold text-slate-900">Detected medicine insights</h2>
          <p className="mt-2 text-sm text-slate-600">This demo result shows a polished result experience powered by the backend analysis pipeline.</p>
        </div>

        <div className="grid gap-6 lg:grid-cols-2">
          {medicines.map((medicine, index) => (
            <div key={`${medicine.brand_name}-${index}`} className="rounded-3xl border border-slate-200 bg-white p-6 shadow-sm">
              <div className="flex items-start justify-between gap-4">
                <div>
                  <p className="text-sm font-semibold text-teal-600">Detected brand</p>
                  <h3 className="mt-1 text-2xl font-semibold text-slate-900">{medicine.brand_name}</h3>
                </div>
                <div className="rounded-full bg-emerald-50 px-3 py-1 text-sm font-semibold text-emerald-700">
                  Save {medicine.estimated_savings}
                </div>
              </div>

              <div className="mt-6 grid gap-4 md:grid-cols-2">
                <div className="rounded-2xl bg-slate-50 p-4">
                  <p className="text-sm text-slate-500">Generic equivalent</p>
                  <p className="mt-1 text-lg font-semibold text-slate-900">{getGenericDisplayValue(medicine)}</p>
                </div>
                <div className="rounded-2xl bg-slate-50 p-4">
                  <p className="text-sm text-slate-500">Estimated savings</p>
                  <p className="mt-1 text-lg font-semibold text-slate-900">{medicine.estimated_savings}</p>
                </div>
              </div>

              <div className="mt-6 rounded-2xl border border-slate-200 bg-slate-50 p-4">
                <div className="flex items-center justify-between">
                  <span className="text-sm text-slate-500">Price comparison</span>
                  <span className="text-sm font-semibold text-slate-700">Brand {medicine.price_brand} vs Generic {medicine.price_generic}</span>
                </div>
              </div>

              <div className="mt-6">
                <h4 className="text-sm font-semibold uppercase tracking-[0.2em] text-slate-500">Simple explanation</h4>
                <p className="mt-2 text-sm leading-6 text-slate-600">{medicine.explanation}</p>
              </div>
            </div>
          ))}
        </div>

        <div className="rounded-3xl border border-amber-200 bg-amber-50 p-6 text-sm text-amber-800">
          <p className="font-semibold">Medical disclaimer</p>
          <p className="mt-2">This tool is for informational purposes only. Always consult your doctor or pharmacist before changing or substituting any medication.</p>
        </div>
      </div>
    </div>
  );
}

export default ResultsPage;
