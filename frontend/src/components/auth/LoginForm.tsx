import React, { useState } from 'react';
import { useAuth } from '../../context/AuthContext';
import { useNavigate, Link } from 'react-router-dom';
import { loginUser } from '../../services/api';
import { LogIn, Mail, Lock, AlertCircle, ArrowRight, Github } from 'lucide-react';
import '../../index.css';

export const LoginForm: React.FC = () => {
  const [username, setUsername] = useState('');
  const [password, setPassword] = useState('');
  const { login } = useAuth();
  const navigate = useNavigate();
  const [error, setError] = useState('');
  const [isLoading, setIsLoading] = useState(false);

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    setError('');
    setIsLoading(true);
    try {
      const data = await loginUser(username, password);
      login(data.access_token);
      navigate('/');
    } catch (err) {
      setError('Invalid credentials. Please check your email and password.');
    } finally {
      setIsLoading(false);
    }
  };

  return (
    <div className="min-h-screen flex bg-gradient-to-br from-slate-100 via-white to-slate-200">
      
      {/* Left Side */}
      <div className="flex flex-1 items-center justify-center px-6">
        <div className="w-full max-w-md rounded-3xl bg-white/70 backdrop-blur-xl p-8 shadow-xl border border-slate-200">

          <div className="flex items-center gap-3 mb-8">
            <div className="h-12 w-12 rounded-2xl bg-blue-600 flex items-center justify-center text-white shadow-lg">
              <LogIn size={22} />
            </div>
            <div>
              <h2 className="text-2xl font-bold text-slate-900">Sign in</h2>
              <p className="text-sm text-slate-500">
                Don't have an account?{' '}
                <Link to="/register" className="font-semibold text-blue-600 hover:underline">
                  Create a free account
                </Link>
              </p>
            </div>
          </div>

          <form onSubmit={handleSubmit} className="space-y-5">
            {error && (
              <div className="flex items-center gap-2 rounded-xl bg-red-50 p-3 text-sm text-red-700 border border-red-200">
                <AlertCircle size={16} />
                {error}
              </div>
            )}

            {/* Email */}
            <div>
              <label className="text-sm font-medium text-slate-700">Email address</label>
              <div className="relative mt-2">
                <Mail className="absolute left-3 top-1/2 -translate-y-1/2 text-slate-400" size={18} />
                <input
                  type="email"
                  required
                  value={username}
                  onChange={(e) => setUsername(e.target.value)}
                  placeholder="you@example.com"
                  className="w-full rounded-xl pl-10 pr-4 py-3 ring-1 ring-slate-300 focus:ring-2 focus:ring-blue-600 outline-none transition"
                />
              </div>
            </div>

            {/* Password */}
            <div>
              <label className="text-sm font-medium text-slate-700">Password</label>
              <div className="relative mt-2">
                <Lock className="absolute left-3 top-1/2 -translate-y-1/2 text-slate-400" size={18} />
                <input
                  type="password"
                  required
                  value={password}
                  onChange={(e) => setPassword(e.target.value)}
                  placeholder="••••••••"
                  className="w-full rounded-xl pl-10 pr-4 py-3 ring-1 ring-slate-300 focus:ring-2 focus:ring-blue-600 outline-none transition"
                />
              </div>
            </div>

            <div className="flex justify-between text-sm">
              <label className="flex items-center gap-2 text-slate-600">
                <input type="checkbox" className="rounded text-blue-600" />
                Remember me
              </label>
              <a href="#" className="text-blue-600 font-medium hover:underline">
                Forgot password?
              </a>
            </div>

            <button
              type="submit"
              disabled={isLoading}
              className="w-full flex items-center justify-center gap-2 rounded-xl bg-blue-600 py-3 text-white font-semibold hover:bg-blue-500 transition active:scale-[0.98]"
            >
              {isLoading ? 'Signing in...' : <>Sign in <ArrowRight size={18} /></>}
            </button>
          </form>

          <div className="my-8 flex items-center">
            <div className="flex-1 border-t border-slate-200" />
            <span className="px-4 text-sm text-slate-400">Or continue with</span>
            <div className="flex-1 border-t border-slate-200" />
          </div>

          <button className="w-full flex items-center justify-center gap-3 rounded-xl py-3 ring-1 ring-slate-300 hover:bg-slate-50 transition">
            <Github size={20} />
            GitHub
          </button>
        </div>
      </div>

      {/* Right Side */}
      <div className="hidden lg:flex flex-1 items-center justify-center bg-gradient-to-br from-slate-900 via-slate-800 to-slate-900 text-white px-12">
        <div className="max-w-lg text-center">
          <h2 className="text-4xl font-bold">Manage tasks with AI</h2>
          <p className="mt-4 text-slate-400">
            Experience the power of conversational task management. Add, track,
            and complete your todos naturally.
          </p>

          <div className="mt-10 rounded-2xl bg-white/5 backdrop-blur-lg p-6 border border-white/10 text-left font-mono text-sm">
            <p><span className="text-blue-400">User:</span> "Add buy groceries to my list"</p>
            <p className="mt-2">
              <span className="text-purple-400">AI:</span>{' '}
              <span className="text-slate-300">"Successfully created todo: buy groceries."</span>
            </p>
          </div>
        </div>
      </div>
    </div>
  );
};
