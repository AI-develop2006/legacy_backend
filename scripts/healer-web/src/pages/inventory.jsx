import React, { useState, useEffect } from 'react';
import Sidebar from '../components/sidebar';
import api from '../api/axios'; // Ensure this points to your axios config

export default function Inventory() {
  const [items, setItems] = useState([]);
  const [loading, setLoading] = useState(true);

  // Fetch inventory from SQLite via FastAPI
  useEffect(() => {
    const fetchInventory = async () => {
      try {
        const response = await api.get('/api/v1/disruptions/inventory'); 
        setItems(response.data);
      } catch (err) {
        console.error("Failed to load inventory:", err);
      } finally {
        setLoading(false);
      }
    };
    fetchInventory();
  }, []);

  return (
    <div className="flex min-h-screen bg-[#020617] text-slate-300">
      <Sidebar />

      <main className="flex-1 p-8 relative">
        {/* Header Section */}
        <header className="mb-12 border-b border-slate-800/50 pb-6">
          <div className="flex items-center gap-2 mb-1">
            <span className="w-2 h-2 rounded-full bg-blue-500 animate-pulse" />
            <span className="text-[10px] font-mono tracking-[0.3em] text-blue-500 uppercase">Secure Link: ERP_DATABASE</span>
          </div>
          <h1 className="text-4xl font-black text-white tracking-tighter uppercase italic">
            Part <span className="text-blue-600 not-italic">Manifest</span>
          </h1>
        </header>

        {/* Inventory Table Container */}
        <div className="bg-[#0f172a]/50 backdrop-blur-xl rounded-3xl border border-slate-800 overflow-hidden shadow-2xl">
          <table className="w-full text-left border-collapse">
            <thead>
              <tr className="bg-slate-900/50 border-b border-slate-800">
                <th className="px-6 py-4 text-[10px] font-mono uppercase tracking-widest text-slate-500">Item ID</th>
                <th className="px-6 py-4 text-[10px] font-mono uppercase tracking-widest text-slate-500">Stock Level</th>
                <th className="px-6 py-4 text-[10px] font-mono uppercase tracking-widest text-slate-500">Unit Cost</th>
                <th className="px-6 py-4 text-[10px] font-mono uppercase tracking-widest text-slate-500">Revenue/Unit</th>
                <th className="px-6 py-4 text-[10px] font-mono uppercase tracking-widest text-slate-500">Status</th>
              </tr>
            </thead>
            <tbody className="divide-y divide-slate-800/50">
              {loading ? (
                <tr>
                  <td colSpan="5" className="px-6 py-12 text-center text-slate-600 animate-pulse font-mono uppercase text-xs">
                    Decrypting ERP Data...
                  </td>
                </tr>
              ) : items.length > 0 ? (
                items.map((item) => (
                  <tr key={item.item_id} className="hover:bg-blue-500/5 transition-colors group">
                    <td className="px-6 py-4 font-bold text-white tracking-tight">{item.item_id}</td>
                    <td className="px-6 py-4 font-mono text-sm">{item.stock_level}</td>
                    <td className="px-6 py-4 font-mono text-sm text-slate-400">${item.original_cost}</td>
                    <td className="px-6 py-4 font-mono text-sm text-blue-400">${item.revenue_per_unit}</td>
                    <td className="px-6 py-4">
                      <span className={`px-2 py-1 rounded text-[10px] font-bold uppercase ${
                        item.stock_level > 100 ? 'bg-green-500/10 text-green-500' : 'bg-red-500/10 text-red-500'
                      }`}>
                        {item.stock_level > 100 ? 'Optimal' : 'Low Stock'}
                      </span>
                    </td>
                  </tr>
                ))
              ) : (
                <tr>
                  <td colSpan="5" className="px-6 py-12 text-center text-slate-600">No inventory found in database.</td>
                </tr>
              )}
            </tbody>
          </table>
        </div>
      </main>
    </div>
  );
}