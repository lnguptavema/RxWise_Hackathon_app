import { useState } from 'react';
import { useNavigate } from 'react-router-dom';
import { analyzePrescription } from '../services/api';

function AnalyzePage() {
  const navigate = useNavigate();
  const [file, setFile] = useState(null);
  const [isUploading, setIsUploading] = useState(false);
  const [error, setError] = useState('');

  const handleSubmit = async (event) => {
    event.preventDefault();
    if (!file) {
      setError('Please choose a prescription image first.');
      return;
    }

    setIsUploading(true);
    setError('');

    const formData = new FormData();
    formData.append('file', file);

    try {
      const response = await analyzePrescription(formData);
      navigate('/results', { state: response.data });
    } catch (err) {
      setError('Analysis failed. Please ensure the backend is running and try again.');
    } finally {
      setIsUploading(false);
    }
  };

  return (
    <div className="min-h-screen bg-gradient-to-br from-slate-50 to-teal-50 px-6 py-16">
      <div className="mx-auto max-w-4xl rounded-3xl border border-slate-200 bg-white p-8 shadow-xl shadow-slate-200/80">
        <div className="max-w-2xl">
          <p className="text-sm font-semibold uppercase tracking-[0.3em] text-teal-600">Upload prescription</p>
          <h1 className="mt-3 text-3xl font-bold text-slate-900">Analyze a prescription image</h1>
          <p className="mt-3 text-slate-600">
            Upload a handwritten or printed prescription and let RxWise AI extract the medicine details.
          </p>
        </div>

        <form onSubmit={handleSubmit} className="mt-8 space-y-6">
          <label className="flex cursor-pointer flex-col items-center justify-center rounded-2xl border border-dashed border-teal-300 bg-teal-50/70 px-8 py-16 text-center hover:border-teal-500">
            <input type="file" accept="image/*" className="hidden" onChange={(e) => setFile(e.target.files[0])} />
            <span className="text-lg font-semibold text-slate-800">Choose prescription image</span>
            <span className="mt-2 text-sm text-slate-600">PNG, JPG, and WEBP are supported.</span>
          </label>

          {file && <p className="text-sm text-slate-600">Selected file: {file.name}</p>}

          {error && <p className="rounded-xl border border-red-200 bg-red-50 px-4 py-3 text-sm text-red-700">{error}</p>}

          <button
            type="submit"
            disabled={isUploading}
            className="rounded-full bg-teal-600 px-6 py-3 font-semibold text-white transition hover:bg-teal-700 disabled:cursor-not-allowed disabled:bg-teal-300"
          >
            {isUploading ? 'Analyzing...' : 'Analyze Prescription'}
          </button>
        </form>
      </div>
    </div>
  );
}

export default AnalyzePage;
