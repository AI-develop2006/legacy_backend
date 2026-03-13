export default function CrisisCard({ data }) {
  if (!data) return null;

  const { ai_profit, manual_profit, split_strategy_alternative } = data.analysis_result;

  return (
    <div className="bg-slate-800 border border-slate-700 rounded-2xl p-6 shadow-xl">
      <div className="flex justify-between items-start mb-6">
        <div>
          <h2 className="text-xl font-bold text-white">Disruption Analysis</h2>
          <p className="text-slate-400 text-sm">AI-Optimized Recovery Plan</p>
        </div>
        <span className="bg-red-500/20 text-red-400 px-3 py-1 rounded-full text-xs font-bold animate-pulse">
          ACTION REQUIRED
        </span>
      </div>

      <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
        {/* Standard Sea Option */}
        <div className="bg-slate-900/50 p-4 rounded-xl border border-slate-700">
          <p className="text-slate-500 text-xs uppercase font-bold">Standard (Sea Only)</p>
          <h3 className="text-2xl font-bold text-slate-300 mt-1">${manual_profit}</h3>
          <p className="text-red-400 text-xs mt-2">● High Risk: Production Shutdown</p>
        </div>

        {/* Your Split Shipment Idea */}
        <div className="bg-blue-600/10 p-4 rounded-xl border border-blue-500/50">
          <p className="text-blue-400 text-xs uppercase font-bold tracking-widest italic">Split Shipment (Air + Sea)</p>
          <h3 className="text-2xl font-bold text-white mt-1">${ai_profit}</h3>
          <p className="text-green-400 text-xs mt-2">● Protected: Line Maintained</p>
          <div className="mt-3 flex gap-2">
             <span className="text-[10px] bg-blue-500/20 px-2 py-0.5 rounded text-blue-300">Air: {split_strategy_alternative.air_units}u</span>
             <span className="text-[10px] bg-blue-500/20 px-2 py-0.5 rounded text-blue-300">Sea: {split_strategy_alternative.sea_units}u</span>
          </div>
        </div>
      </div>
      
      <button className="w-full mt-6 bg-blue-600 hover:bg-blue-500 text-white font-bold py-3 rounded-xl transition-all active:scale-95">
        Approve & Execute Split POs
      </button>
    </div>
  );
}