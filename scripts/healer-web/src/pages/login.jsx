import { useState } from 'react';
import { login, signup } from '../api/auth';
import { useNavigate } from 'react-router-dom';

export default function Auth() {
  const [isLogin, setIsLogin] = useState(true); // Toggle State
  const [formData, setFormData] = useState({ username: '', email: '', password: '' });
  const [error, setError] = useState('');
  const [isLoading, setIsLoading] = useState(false);
  const navigate = useNavigate();

  const handleSubmit = async (e) => {
    e.preventDefault();
    setIsLoading(true);
    setError('');

    try {
      if (isLogin) {
        // Handle Login logic
        await login(formData.username, formData.password);
        navigate('/');
      } else {
        // Handle Signup logic
        await signup(formData.username, formData.email, formData.password);
        setIsLogin(true); // Switch to login after successful signup
        setError('Registration successful! Please log in.');
      }
    } catch (err) {
      setError(isLogin ? 'AUTH_ERROR: Invalid Credentials' : 'REG_ERROR: Account already exists');
    } finally {
      setIsLoading(false);
    }
  };

  return (
    <div className="min-h-screen bg-[#0a0f1a] flex font-sans">
      
      {/* Left Side: Professional Branding */}
      <div className="hidden lg:flex lg:w-3/5 bg-slate-900 relative border-r border-slate-800 flex-col justify-center items-center px-12">
        <div className="relative z-10 text-center">
          <div className="inline-flex items-center justify-center w-20 h-20 bg-blue-600 rounded-3xl mb-6 shadow-lg shadow-blue-500/20">
             <span className="text-3xl font-black text-white italic">H</span>
          </div>
          <h2 className="text-5xl font-black text-white tracking-tighter mb-4">HEALER <span className="text-blue-500">AI</span></h2>
          <p className="text-slate-400 text-xl max-w-md mx-auto">Supply Chain Resilience Orchestrator</p>
        </div>
      </div>

      {/* Right Side: Toggleable Form */}
      <div className="w-full lg:w-2/5 flex flex-col justify-center px-8 md:px-16 bg-[#0f172a]">
        <div className="max-w-sm w-full mx-auto">
          
          {/* Toggle Tabs */}
          <div className="flex mb-8 bg-slate-800/50 p-1 rounded-lg border border-slate-700">
            <button 
              onClick={() => setIsLogin(true)}
              className={`flex-1 py-2 text-xs font-bold uppercase tracking-widest rounded-md transition-all ${isLogin ? 'bg-blue-600 text-white' : 'text-slate-500 hover:text-slate-300'}`}
            >
              Login
            </button>
            <button 
              onClick={() => setIsLogin(false)}
              className={`flex-1 py-2 text-xs font-bold uppercase tracking-widest rounded-md transition-all ${!isLogin ? 'bg-blue-600 text-white' : 'text-slate-500 hover:text-slate-300'}`}
            >
              Register
            </button>
          </div>

          <h3 className="text-2xl font-bold text-white mb-2 italic">
            {isLogin ? 'Operator Clearance' : 'System Registration'}
          </h3>
          <p className="text-slate-500 text-sm mb-8">
            {isLogin ? 'Identify yourself to access global logic.' : 'Create your secure ID on the network.'}
          </p>

          {error && (
            <div className={`p-4 mb-6 text-[10px] font-mono border-l-4 ${error.includes('successful') ? 'bg-green-500/10 border-green-500 text-green-400' : 'bg-red-500/10 border-red-500 text-red-400'}`}>
              [LOG]: {error}
            </div>
          )}

          <form onSubmit={handleSubmit} className="space-y-4">
            <div>
              <label className="text-[10px] uppercase tracking-widest text-slate-500 font-bold mb-1 block">Username</label>
              <input
                type="text"
                className="w-full bg-slate-800/50 border border-slate-700 rounded-lg px-4 py-3 text-white outline-none focus:border-blue-500 transition-all"
                placeholder="USER_01"
                required
                onChange={(e) => setFormData({...formData, username: e.target.value})}
              />
            </div>

            {!isLogin && (
              <div>
                <label className="text-[10px] uppercase tracking-widest text-slate-500 font-bold mb-1 block">Email Address</label>
                <input
                  type="email"
                  className="w-full bg-slate-800/50 border border-slate-700 rounded-lg px-4 py-3 text-white outline-none focus:border-blue-500 transition-all"
                  placeholder="admin@supplychain.ai"
                  required
                  onChange={(e) => setFormData({...formData, email: e.target.value})}
                />
              </div>
            )}

            <div>
              <label className="text-[10px] uppercase tracking-widest text-slate-500 font-bold mb-1 block">Access Code</label>
              <input
                type="password"
                className="w-full bg-slate-800/50 border border-slate-700 rounded-lg px-4 py-3 text-white outline-none focus:border-blue-500 transition-all"
                placeholder="••••••••"
                required
                onChange={(e) => setFormData({...formData, password: e.target.value})}
              />
            </div>

            <button
              disabled={isLoading}
              className="w-full bg-blue-600 hover:bg-blue-700 text-white font-bold py-4 rounded-lg uppercase tracking-widest text-xs transition-all active:scale-95 disabled:opacity-50 mt-4"
            >
              {isLoading ? 'Processing...' : isLogin ? 'Initiate Session' : 'Register Operator'}
            </button>
          </form>
        </div>
      </div>
    </div>
  );
}