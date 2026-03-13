import React from 'react';
import { Link, useLocation } from 'react-router-dom';

export default function Sidebar() {
    const location = useLocation();

    // Helper function to check if a link is active for styling
    const isActive = (path) => location.pathname === path;

    return (
        <aside className="w-64 bg-[#0a0f1a] border-r border-slate-800 p-6 hidden md:flex flex-col h-screen sticky top-0">
            {/* Brand Logo */}
            <div className="flex items-center gap-3 mb-10 px-2">
                <div className="w-8 h-8 bg-blue-600 rounded-lg flex items-center justify-center font-black text-white italic">H</div>
                <div className="text-xl font-black tracking-tighter text-white">HEALER</div>
            </div>

            <nav className="space-y-2 flex-1">
                {/* Dashboard Link */}
                <Link
                    to="/"
                    className={`flex items-center gap-3 p-3 rounded-xl font-medium transition-all ${isActive('/')
                            ? 'bg-blue-600/10 text-blue-500 shadow-[inset_0_0_10px_rgba(59,130,246,0.1)]'
                            : 'text-slate-400 hover:text-white hover:bg-slate-800/50'
                        }`}
                >
                    <span className="text-sm uppercase tracking-widest font-bold">Dashboard</span>
                </Link>

                {/* Inventory Link */}
                <Link
                    to="/inventory"
                    className={`flex items-center gap-3 p-3 rounded-xl font-medium transition-all ${isActive('/inventory')
                            ? 'bg-blue-600/10 text-blue-500 shadow-[inset_0_0_10px_rgba(59,130,246,0.1)]'
                            : 'text-slate-400 hover:text-white hover:bg-slate-800/50'
                        }`}
                >
                    <span className="text-sm uppercase tracking-widest font-bold">Inventory</span>
                </Link>

                {/* Contracts Link */}
                <Link
                    to="/contracts"
                    className={`flex items-center gap-3 p-3 rounded-xl font-medium transition-all ${isActive('/contracts')
                            ? 'bg-blue-600/10 text-blue-500 shadow-[inset_0_0_10px_rgba(59,130,246,0.1)]'
                            : 'text-slate-400 hover:text-white hover:bg-slate-800/50'
                        }`}
                >
                    <span className="text-sm uppercase tracking-widest font-bold">Contracts (RAG)</span>
                </Link>

                {/* Analytics Link (Placeholder) */}
                <Link
                    to="/analytics"
                    className={`flex items-center gap-3 p-3 rounded-xl font-medium transition-all ${isActive('/analytics')
                            ? 'bg-blue-600/10 text-blue-500 shadow-[inset_0_0_10px_rgba(59,130,246,0.1)]'
                            : 'text-slate-400 hover:text-white hover:bg-slate-800/50'
                        }`}
                >
                    <span className="text-sm uppercase tracking-widest font-bold">Analytics</span>
                </Link>
            </nav>

            {/* Logout / User Section */}
            <div className="pt-6 border-t border-slate-800">
                <button
                    onClick={() => { localStorage.removeItem('token'); window.location.reload(); }}
                    className="w-full text-left p-3 text-slate-500 hover:text-red-400 transition-colors text-xs font-bold uppercase tracking-widest"
                >
                    Terminate Session
                </button>
            </div>
        </aside>
    );
}