import { Link } from 'react-router-dom';

const features = [
  'Upload prescription images securely',
  'Extract medicine names with OCR',
  'Discover generic alternatives and savings',
  'Receive simple medicine explanations',
];

function HomePage() {
  return (
    <div className="min-h-screen bg-gradient-to-br from-teal-50 via-white to-emerald-50">
      <main className="mx-auto flex max-w-7xl flex-col px-6 py-16 lg:px-8">
        <section className="grid items-center gap-10 lg:grid-cols-[1.1fr_0.9fr]">
          <div className="space-y-6">
            <div className="inline-flex items-center rounded-full border border-teal-200 bg-white px-4 py-2 text-sm font-medium text-teal-700 shadow-sm">
             Helping you find affordable generic medicines
            </div>
            <h1 className="text-4xl font-bold tracking-tight text-slate-900 sm:text-5xl">
         Scan your prescription and discover affordable generic medicine alternatives.   </h1>
            <p className="max-w-2xl text-lg text-slate-600">
        RxWise AI helps you read handwritten or printed prescriptions, understand the medicines you've been prescribed, and find lower-cost generic alternatives. It also shows an estimated price comparison so you can make more informed healthcare decisions.    </p>
            <div className="flex flex-wrap gap-4">
              <Link
                to="/analyze"
                className="rounded-full bg-teal-600 px-6 py-3 font-semibold text-white transition hover:bg-teal-700"
              >
                Scan Prescription
              </Link>
              <a
                href="#features"
                className="rounded-full border border-slate-300 bg-white px-6 py-3 font-semibold text-slate-700 transition hover:border-teal-400 hover:text-teal-700"
              >
              See How It Works
              </a>
            </div>
          </div>

          <div className="rounded-3xl border border-teal-100 bg-white p-8 shadow-xl shadow-teal-100/60">
            <div className="rounded-2xl bg-slate-900 p-6 text-white">
              <p className="text-sm uppercase tracking-[0.3em] text-teal-300">Prescription Analysis</p>
              <h2 className="mt-3 text-2xl font-semibold">Understand your prescription in just a few seconds.</h2>
              <ul className="mt-6 space-y-3 text-sm text-slate-300">
                {features.map((item) => (
                  <li key={item} className="flex items-start gap-2">
                    <span className="mt-1 h-2.5 w-2.5 rounded-full bg-emerald-400" />
                    <span>{item}</span>
                  </li>
                ))}
              </ul>
            </div>
          </div>
        </section>

        <section id="features" className="mt-20 grid gap-6 md:grid-cols-3">
          {[
            ['Scan with AI', 'Upload a prescription image and let AI identify the medicines, even if the handwriting is difficult to read.'],
            ['Find Generic Medicines', 'See commonly available generic alternatives for branded medicines along with their active ingredients.'],
            ['Save on Medicine Costs', ' Simple medicine explanationsCompare estimated prices and see how choosing generic medicines could help reduce your healthcare expenses.'],
          ].map(([title, text]) => (
            <div key={title} className="rounded-2xl border border-slate-200 bg-white p-6 shadow-sm">
              <h3 className="text-lg font-semibold text-slate-900">{title}</h3>
              <p className="mt-2 text-sm text-slate-600">{text}</p>
            </div>
          ))}
        </section>
      </main>
    </div>
  );
}

export default HomePage;
