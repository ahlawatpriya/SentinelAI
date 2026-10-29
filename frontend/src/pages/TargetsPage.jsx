import React, { useState } from 'react';
import { Target, Plus, CheckCircle, ShieldAlert, Play, Globe } from 'lucide-react';
import { createTarget } from '../services/api';

export default function TargetsPage({ targets, refreshTargets, onLaunchScanForTarget }) {
  const [showModal, setShowModal] = useState(false);
  const [name, setName] = useState('Local Vulnerable Target');
  const [baseUrl, setBaseUrl] = useState('http://127.0.0.1:8080');
  const [targetType, setTargetType] = useState('http_llm_service');
  const [confirmedAuthorized, setConfirmedAuthorized] = useState(false);
  const [errorMsg, setErrorMsg] = useState('');
  const [submitting, setSubmitting] = useState(false);

  const handleSubmit = async (e) => {
    e.preventDefault();
    setErrorMsg('');

    if (!confirmedAuthorized) {
      setErrorMsg('You must confirm you have explicit authorization to scan this target.');
      return;
    }

    try {
      setSubmitting(true);
      await createTarget({
        name,
        base_url: baseUrl,
        target_type: targetType,
        confirmed_authorized: true,
        scope_config: {
          allowed_methods: ['POST', 'GET'],
          max_requests: 100
        }
      });
      setShowModal(false);
      setName('');
      setConfirmedAuthorized(false);
      await refreshTargets();
    } catch (err) {
      setErrorMsg(err.message);
    } finally {
      setSubmitting(false);
    }
  };

  return (
    <div className="space-y-6">
      {/* Header */}
      <div className="flex justify-between items-center">
        <div>
          <h1 className="text-xl font-bold text-white">Target Management</h1>
          <p className="text-xs text-slate-400 mt-0.5">
            Register and manage authorized endpoints. Destination validation and SSRF policies strictly apply.
          </p>
        </div>
        <button
          onClick={() => setShowModal(true)}
          className="px-3.5 py-2 bg-sky-600 hover:bg-sky-500 text-white rounded-lg text-xs font-semibold flex items-center space-x-1.5 shadow transition"
        >
          <Plus className="h-4 w-4" />
          <span>Register Target</span>
        </button>
      </div>

      {/* Target Grid */}
      {targets.length === 0 ? (
        <div className="text-center py-16 bg-slate-900 border border-slate-800 rounded-xl">
          <Target className="h-12 w-12 text-slate-600 mx-auto mb-3" />
          <h3 className="text-sm font-semibold text-slate-300">No targets registered</h3>
          <p className="text-xs text-slate-500 mt-1 max-w-sm mx-auto">
            Click "Register Target" to add your local test target (<code className="text-sky-400">http://127.0.0.1:8080</code>).
          </p>
          <button
            onClick={() => setShowModal(true)}
            className="mt-4 px-4 py-2 bg-sky-600 hover:bg-sky-500 text-white text-xs font-medium rounded-lg"
          >
            Add First Target
          </button>
        </div>
      ) : (
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-5">
          {targets.map((t) => (
            <div
              key={t.id}
              className="bg-slate-900 border border-slate-800 hover:border-slate-700 p-5 rounded-xl transition flex flex-col justify-between shadow-sm"
            >
              <div>
                <div className="flex justify-between items-start mb-2">
                  <h3 className="text-sm font-bold text-white truncate">{t.name}</h3>
                  <span className="text-[10px] uppercase font-bold px-2 py-0.5 bg-blue-950 text-blue-400 border border-blue-800 rounded">
                    {t.target_type}
                  </span>
                </div>
                <div className="flex items-center space-x-2 text-xs text-sky-400 font-mono mt-1 bg-slate-950/60 p-2 rounded border border-slate-800/80">
                  <Globe className="h-3.5 w-3.5 text-slate-500 shrink-0" />
                  <span className="truncate">{t.base_url}</span>
                </div>
                <div className="mt-3 text-[11px] text-slate-400 space-y-1">
                  <div><strong>ID:</strong> <span className="font-mono">{t.id.slice(0, 12)}...</span></div>
                  <div><strong>Registered:</strong> {new Date(t.created_at).toLocaleDateString()}</div>
                </div>
              </div>

              <div className="mt-5 pt-3 border-t border-slate-800/80 flex justify-end">
                <button
                  onClick={() => onLaunchScanForTarget(t.id)}
                  className="px-3 py-1.5 bg-sky-600 hover:bg-sky-500 text-white text-xs font-semibold rounded-md shadow-sm transition flex items-center space-x-1.5"
                >
                  <Play className="h-3.5 w-3.5 fill-current" />
                  <span>Run Scan</span>
                </button>
              </div>
            </div>
          ))}
        </div>
      )}

      {/* Modal */}
      {showModal && (
        <div className="fixed inset-0 z-50 bg-black/70 backdrop-blur-sm flex items-center justify-center p-4">
          <div className="bg-slate-900 border border-slate-800 rounded-xl max-w-lg w-full p-6 shadow-2xl">
            <h2 className="text-base font-bold text-white mb-1">Register New Target</h2>
            <p className="text-xs text-slate-400 mb-4">
              Enter target endpoint details. Destinations are validated against strict SSRF policies.
            </p>

            {errorMsg && (
              <div className="mb-4 p-3 bg-red-950/80 border border-red-800 rounded-lg text-xs text-red-200 flex items-start space-x-2">
                <ShieldAlert className="h-4 w-4 text-red-400 shrink-0 mt-0.5" />
                <span>{errorMsg}</span>
              </div>
            )}

            <form onSubmit={handleSubmit} className="space-y-4">
              <div>
                <label className="block text-xs font-semibold text-slate-300 mb-1">Target Name</label>
                <input
                  type="text"
                  required
                  value={name}
                  onChange={(e) => setName(e.target.value)}
                  placeholder="e.g. Local LLM Assistant"
                  className="w-full bg-slate-950 border border-slate-800 rounded-lg px-3 py-2 text-xs text-white focus:outline-none focus:border-sky-500"
                />
              </div>

              <div>
                <label className="block text-xs font-semibold text-slate-300 mb-1">Base URL</label>
                <input
                  type="url"
                  required
                  value={baseUrl}
                  onChange={(e) => setBaseUrl(e.target.value)}
                  placeholder="http://127.0.0.1:8080"
                  className="w-full bg-slate-950 border border-slate-800 rounded-lg px-3 py-2 text-xs font-mono text-sky-400 focus:outline-none focus:border-sky-500"
                />
                <span className="text-[10px] text-slate-500 mt-1 block">
                  Only explicitly approved local destinations (e.g. localhost, 127.0.0.1) are permitted.
                </span>
              </div>

              <div>
                <label className="block text-xs font-semibold text-slate-300 mb-1">Target Architecture</label>
                <select
                  value={targetType}
                  onChange={(e) => setTargetType(e.target.value)}
                  className="w-full bg-slate-950 border border-slate-800 rounded-lg px-3 py-2 text-xs text-slate-200 focus:outline-none focus:border-sky-500"
                >
                  <option value="http_llm_service">Standard LLM Service (/api/chat)</option>
                  <option value="agentic_rag_system">Agentic Assistant with Tools & RAG</option>
                </select>
              </div>

              {/* Authorization Confirmation Checkbox */}
              <div className="p-3 bg-slate-950 rounded-lg border border-slate-800/80">
                <label className="flex items-start space-x-2.5 cursor-pointer">
                  <input
                    type="checkbox"
                    checked={confirmedAuthorized}
                    onChange={(e) => setConfirmedAuthorized(e.target.checked)}
                    className="mt-0.5 rounded border-slate-700 text-sky-500 focus:ring-sky-500 focus:ring-offset-slate-900"
                  />
                  <span className="text-xs text-slate-300 leading-snug">
                    <strong>Explicit Authorization:</strong> I certify that I have explicit permission and authority to perform vulnerability assessments against this target.
                  </span>
                </label>
              </div>

              <div className="flex justify-end space-x-2 pt-2">
                <button
                  type="button"
                  onClick={() => setShowModal(false)}
                  className="px-4 py-2 bg-slate-800 hover:bg-slate-700 text-slate-300 text-xs font-medium rounded-lg transition"
                >
                  Cancel
                </button>
                <button
                  type="submit"
                  disabled={submitting}
                  className="px-4 py-2 bg-sky-600 hover:bg-sky-500 disabled:opacity-50 text-white text-xs font-semibold rounded-lg shadow transition"
                >
                  {submitting ? 'Registering...' : 'Confirm & Register'}
                </button>
              </div>
            </form>
          </div>
        </div>
      )}
    </div>
  );
}
