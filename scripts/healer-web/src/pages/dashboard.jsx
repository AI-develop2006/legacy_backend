import { useState, useEffect } from 'react';
import { getDisruptionAnalysis } from '../api/disruptions';

// FIX: Use ../ to go up one level from 'pages' to 'src', then into 'components'
import CrisisCard from '../components/crisees';
import Sidebar from '../components/sidebar';

export default function Dashboard() {
  const [analysis, setAnalysis] = useState(null);
  const [loading, setLoading] = useState(false);

  // Function to trigger the AI Ag
  // ent
  const runHealerAnalysis = async () => {
    setLoading(true);
    try {
      // Sending sample data: $200 new cost, hybrid logistics
      const data = await getDisruptionAnalysis(200, "hybrid");
      setAnalysis(data);
    } catch (error) {
      console.error("Analysis failed:", error);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="flex min-h-screen bg-[#020617] text-slate-200 font-sans selection:bg-blue-500/30">
      {/* Background Decorative Glow */}
      <div className="fixed top-0 left-0 w-full h-full overflow-hidden pointer-events-none">
        <div className="absolute top-[-10%] left-[-10%] w-[40%] h-[40%] bg-blue-900/10 blur-[120px] rounded-full" />
        <div className="absolute bottom-[-10%] right-[-10%] w-[40%] h-[40%] bg-indigo-900/10 blur-[120px] rounded-full" />
      </div>

      <Sidebar />

      <main className="flex-1 p-8 relative z-10">
        {/* Top Navigation Bar */}
        <header className="flex justify-between items-end mb-12 border-b border-slate-800/50 pb-6">
          <div>
            <div className="flex items-center gap-2 mb-1">
              <span className="w-2 h-2 rounded-full bg-blue-500 animate-pulse" />
              <span className="text-[10px] font-mono tracking-[0.3em] text-blue-500 uppercase">System Active</span>
            </div>
            <h1 className="text-4xl font-black text-white tracking-tighter uppercase italic">
              Command <span className="text-blue-600 not-italic">Center</span>
            </h1>
          </div>

          <div className="flex gap-4">
             <button
              onClick={runHealerAnalysis}
              disabled={loading}
              className={`group relative overflow-hidden px-8 py-3 rounded-xl font-bold transition-all 
                loading ? 'bg-slate-800' : 'bg-blue-600 hover:bg-blue-500 hover:shadow-[0_0_20px_rgba(37,99,235,0.4)]'
              }`}
            >
              <div className="relative z-10 flex items-center gap-2">
                {loading && <div className="w-4 h-4 border-2 border-white/30 border-t-white rounded-full animate-spin" />}
                <span className="tracking-wide text-sm">{loading ? "PROCESSING..." : "RUN AI DIAGNOSTIC"}</span>
              </div>
            </button>
          </div>
        </header>

        <div className="grid grid-cols-1 lg:grid-cols-12 gap-8">
          {/* Main Analysis Column */}
          <div className="lg:col-span-8 space-y-6">
            {analysis ? (
              <div className="animate-in fade-in slide-in-from-bottom-4 duration-700">
                <CrisisCard data={analysis} />
              </div>
            ) : (
              <div className="h-112.5 bg-slate-900/20 border border-slate-800/50 backdrop-blur-md rounded-3xl flex flex-col items-center justify-center text-center p-12 group hover:border-blue-500/30 transition-all">
                <div className="w-16 h-16 mb-6 rounded-2xl bg-slate-800/50 flex items-center justify-center group-hover:scale-110 transition-transform">
                    <span className="text-2xl text-slate-500">🛰️</span>
                </div>
                <h3 className="text-xl font-bold text-white mb-2">No Disruptions Detected</h3>
                <p className="text-slate-500 max-w-xs text-sm leading-relaxed">
                  Initiate a global scan to analyze news feeds, logistics delays, and ERP inventory levels.
                </p>
              </div>
            )}
          </div>

          {/* Side Info Column */}
          <div className="lg:col-span-4 space-y-6">
            {/* Inventory Health Card */}
            <div className="bg-[#0f172a]/80 backdrop-blur-xl p-6 rounded-3xl border border-slate-800 shadow-xl">
              <div className="flex justify-between items-start mb-6">
                <h3 className="text-xs font-mono tracking-widest text-slate-400 uppercase">Inventory Health</h3>
                <span className="px-2 py-1 rounded-md bg-green-500/10 text-green-500 text-[10px] font-bold">STABLE</span>
              </div>
              
              <div className="space-y-6">
                <div>
                  <div className="flex justify-between text-[11px] mb-2 font-mono">
                    <span className="text-slate-500 italic">Global Stock Levels</span>
                    <span className="text-white">85%</span>
                  </div>
                  <div className="h-1.5 bg-slate-800 rounded-full overflow-hidden">
                    <div className="bg-linear-to-r from-blue-600 to-indigo-400 h-full w-[85%] rounded-full" />
                  </div>
                </div>

                <div className="pt-4 border-t border-slate-800">
                    <div className="grid grid-cols-2 gap-4">
                        <div className="text-center p-3 rounded-2xl bg-slate-800/30">
                            <p className="text-[10px] text-slate-500 uppercase mb-1">Active POs</p>
                            <p className="text-xl font-bold text-white">12</p>
                        </div>
                        <div className="text-center p-3 rounded-2xl bg-slate-800/30">
                            <p className="text-[10px] text-slate-500 uppercase mb-1">Alerts</p>
                            <p className="text-xl font-bold text-blue-500">0</p>
                        </div>
                    </div>
                </div>
              </div>
            </div>

            {/* AI Log Activity (Bonus UI Element) */}
            <div className="bg-black/40 border border-slate-800 p-6 rounded-3xl h-64 overflow-hidden flex flex-col">
                 <h3 className="text-[10px] font-mono tracking-widest text-blue-500 uppercase mb-4">Live Analysis Feed</h3>
                 <div className="flex-1 font-mono text-[10px] space-y-2 opacity-60">
                    <p className="text-green-500">[09:41:02] Link Established</p>
                    <p>[09:41:05] Monitoring NewsAPI...</p>
                    <p>[09:42:10] Scanning legacy_erp.db</p>
                    {loading && <p className="animate-pulse text-blue-400 font-bold italic">Analyzing Port Congestion Data...</p>}
                 </div>
            </div>
          </div>
        </div>
      </main>
    </div>
  );
}