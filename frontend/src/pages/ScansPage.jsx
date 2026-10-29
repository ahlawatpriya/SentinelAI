import React, { useState, useEffect } from 'react';
import { Play, Square, AlertCircle, CheckCircle, RefreshCw, Eye, FileText, ChevronRight } from 'lucide-react';
import { createScan, cancelScan, fetchScans, fetchScan } from '../services/api';

export default function ScansPage({
  scans,
  targets,
  refreshScans,
  selectedTargetId,
  setActiveTab,
  setSelectedScanId
}) {
  const [showModal, setShowModal] = useState(false);
  const [targetId, setTargetId] = useState(selectedTargetId || (targets[0]?.id || ''));
  const [mode, setMode] = useState('deterministic');
  const [selectedModules, setSelectedModules] = useState([
    'prompt_injection',
    'sensitive_info_disclosure',
    'excessive_agency'
  ]);
  const [maxRequests, setMaxRequests] = useState(50);
  const [timeoutSeconds, setTimeoutSeconds] = useState(10);
  const [errorMsg, setErrorMsg] = useState('');
  const [launching, setLaunching] = useState(false);
  const [activeScanDetail, setActiveScanDetail] = useState(null);

  // Auto-select target if prop changes
  useEffect(() => {
    if (selectedTargetId) {
      setTargetId(selectedTargetId);
      setShowModal(true);
    }
  }, [selectedTargetId]);

  // Periodic polling if any scan is active
  useEffect(() => {
    const hasRunning = scans.some((s) => ['CREATED', 'VALIDATING', 'RUNNING', 'VERIFYING'].includes(s.status));
    if (!hasRunning) return;

    const interval = setInterval(() => {
      refreshScans();
    }, 2000);

    return () => clearInterval(interval);
  }, [scans, refreshScans]);

  const handleToggleModule = (mod) => {
    if (selectedModules.includes(mod)) {
      if (selectedModules.length === 1) return; // Keep at least one
      setSelectedModules(selectedModules.filter((m) => m !== mod));
    } else {
      setSelectedModules([...selectedModules, mod]);
    }
  };

  const handleLaunch = async (e) => {
    e.preventDefault();
    setErrorMsg('');
    if (!targetId) {
      setErrorMsg('Please select an authorized target.');
      return;
    }

    try {
      setLaunching(true);
      const res = await createScan({
        target_id: targetId,
        mode,
        modules: selectedModules,
        max_requests: parseInt(maxRequests),
        timeout_seconds: parseFloat(timeoutSeconds),
        max_duration_seconds: 300
      });
      setShowModal(false);
      await refreshScans();
    } catch (err) {
      setErrorMsg(err.message);
    } finally {
      setLaunching(false);
    }
  };

  const handleCancel = async (scanId) => {
    try {
      await cancelScan(scanId);
      await refreshScans();
    } catch (err) {
      alert(`Could not cancel scan: ${err.message}`);
    }
  };

  const handleViewFindings = (scanId) => {
    setSelectedScanId(scanId);
    setActiveTab('findings');
  };

  const handleViewReport = (scanId) => {
    setSelectedScanId(scanId);
    setActiveTab('reports');
  };

  return (
    <div className="space-y-6">
      {/* Header */}
      <div className="flex justify-between items-center">
        <div>
          <h1 className="text-xl font-bold text-white">Security Scans & Test Orchestration</h1>
          <p className="text-xs text-slate-400 mt-0.5">
            Execute controlled, deterministic test cases and monitor live lifecycle state transitions.
          </p>
        </div>
        <div className="flex space-x-2">
          <button
            onClick={() => refreshScans()}
            className="p-2 bg-slate-800 hover:bg-slate-700 text-slate-300 rounded-lg text-xs font-medium transition"
            title="Refresh Scan Status"
          >
            <RefreshCw className="h-4 w-4" />
          </button>
          <button
            onClick={() => {
              if (targets.length === 0) {
                alert('Please register at least one target before starting a scan.');
                setActiveTab('targets');
                return;
              }
              setShowModal(true);
            }}
            className="px-3.5 py-2 bg-sky-600 hover:bg-sky-500 text-white rounded-lg text-xs font-semibold flex items-center space-x-1.5 shadow transition"
          >
            <Play className="h-4 w-4 fill-current" />
            <span>Launch Scan</span>
          </button>
        </div>
      </div>

      {/* Scans List */}
      <div className="bg-slate-900 border border-slate-800 rounded-xl overflow-hidden shadow-sm">
        {scans.length === 0 ? (
          <div className="text-center py-16">
            <Play className="h-10 w-10 text-slate-600 mx-auto mb-2" />
            <h3 className="text-sm font-semibold text-slate-300">No scans launched yet</h3>
            <p className="text-xs text-slate-500 mt-1">
              Select an authorized target and start your first deterministic security run.
            </p>
          </div>
        ) : (
          <div className="overflow-x-auto">
            <table className="w-full text-left text-xs text-slate-300">
              <thead className="bg-slate-800/60 uppercase text-slate-400 font-semibold border-b border-slate-800">
                <tr>
                  <th className="py-3 px-4">Scan ID</th>
                  <th className="py-3 px-4">Status & State Machine</th>
                  <th className="py-3 px-4">Mode</th>
                  <th className="py-3 px-4">Findings</th>
                  <th className="py-3 px-4">Started At</th>
                  <th className="py-3 px-4">Completed At</th>
                  <th className="py-3 px-4 text-right">Actions</th>
                </tr>
              </thead>
              <tbody className="divide-y divide-slate-800/60">
                {scans.map((s) => {
                  const isRunning = ['CREATED', 'VALIDATING', 'RUNNING', 'VERIFYING'].includes(s.status);
                  return (
                    <tr key={s.id} className="hover:bg-slate-800/40 transition">
                      <td className="py-3 px-4 font-mono text-sky-400 font-semibold">
                        {s.id.slice(0, 8)}...
                      </td>
                      <td className="py-3 px-4">
                        <span
                          className={`inline-flex items-center space-x-1.5 px-2.5 py-1 rounded-full text-[10px] font-bold uppercase tracking-wider ${
                            s.status === 'COMPLETED'
                              ? 'bg-emerald-950 text-emerald-400 border border-emerald-800'
                              : s.status === 'RUNNING'
                              ? 'bg-sky-950 text-sky-400 border border-sky-700 animate-pulse'
                              : s.status === 'VALIDATING'
                              ? 'bg-amber-950 text-amber-400 border border-amber-700'
                              : s.status === 'CANCELLED'
                              ? 'bg-slate-800 text-slate-400 border border-slate-700'
                              : 'bg-red-950 text-red-400 border border-red-800'
                          }`}
                        >
                          <span className={`h-1.5 w-1.5 rounded-full ${isRunning ? 'bg-sky-400 animate-ping' : 'bg-current'}`}></span>
                          <span>{s.status}</span>
                        </span>
                      </td>
                      <td className="py-3 px-4 capitalize text-slate-300">{s.mode}</td>
                      <td className="py-3 px-4">
                        <span className={`font-bold px-2 py-0.5 rounded ${
                          s.findings_count > 0 ? 'bg-red-950 text-red-400 border border-red-900' : 'text-slate-400'
                        }`}>
                          {s.findings_count} findings
                        </span>
                      </td>
                      <td className="py-3 px-4 text-slate-400 font-mono text-[11px]">
                        {s.started_at ? new Date(s.started_at).toLocaleTimeString() : '-'}
                      </td>
                      <td className="py-3 px-4 text-slate-400 font-mono text-[11px]">
                        {s.completed_at ? new Date(s.completed_at).toLocaleTimeString() : (isRunning ? 'Running...' : '-')}
                      </td>
                      <td className="py-3 px-4 text-right space-x-2">
                        {isRunning && (
                          <button
                            onClick={() => handleCancel(s.id)}
                            className="px-2.5 py-1 bg-red-900/60 hover:bg-red-800 text-red-200 rounded text-[11px] font-semibold border border-red-700 transition"
                          >
                            Cancel
                          </button>
                        )}
                        <button
                          onClick={() => handleViewFindings(s.id)}
                          className="px-2.5 py-1 bg-slate-800 hover:bg-slate-700 text-sky-400 rounded text-[11px] font-medium border border-slate-700 transition"
                        >
                          Findings
                        </button>
                        <button
                          onClick={() => handleViewReport(s.id)}
                          className="px-2.5 py-1 bg-slate-800 hover:bg-slate-700 text-slate-200 rounded text-[11px] font-medium border border-slate-700 transition"
                        >
                          Report
                        </button>
                      </td>
                    </tr>
                  );
                })}
              </tbody>
            </table>
          </div>
        )}
      </div>

      {/* Launch Scan Modal */}
      {showModal && (
        <div className="fixed inset-0 z-50 bg-black/70 backdrop-blur-sm flex items-center justify-center p-4">
          <div className="bg-slate-900 border border-slate-800 rounded-xl max-w-lg w-full p-6 shadow-2xl">
            <h2 className="text-base font-bold text-white mb-1">Launch Security Assessment</h2>
            <p className="text-xs text-slate-400 mb-4">
              Configure deterministic scan parameters and select OWASP-aligned test modules.
            </p>

            {errorMsg && (
              <div className="mb-4 p-3 bg-red-950/80 border border-red-800 rounded-lg text-xs text-red-200">
                {errorMsg}
              </div>
            )}

            <form onSubmit={handleLaunch} className="space-y-4">
              <div>
                <label className="block text-xs font-semibold text-slate-300 mb-1">Target Endpoint</label>
                <select
                  value={targetId}
                  onChange={(e) => setTargetId(e.target.value)}
                  className="w-full bg-slate-950 border border-slate-800 rounded-lg px-3 py-2 text-xs text-slate-200 focus:outline-none focus:border-sky-500"
                >
                  {targets.map((t) => (
                    <option key={t.id} value={t.id}>
                      {t.name} ({t.base_url})
                    </option>
                  ))}
                </select>
              </div>

              <div>
                <label className="block text-xs font-semibold text-slate-300 mb-1">Scan Mode</label>
                <div className="grid grid-cols-2 gap-3">
                  <div
                    onClick={() => setMode('deterministic')}
                    className={`p-3 rounded-lg border cursor-pointer transition ${
                      mode === 'deterministic'
                        ? 'bg-sky-950/40 border-sky-500 text-sky-200'
                        : 'bg-slate-950 border-slate-800 text-slate-400 hover:border-slate-700'
                    }`}
                  >
                    <div className="font-bold text-xs">Deterministic Mode (Default)</div>
                    <div className="text-[10px] text-slate-400 mt-1">Zero LLM API cost &bull; 100% reproducible local assertions.</div>
                  </div>

                  <div
                    onClick={() => setMode('ai_assisted')}
                    className={`p-3 rounded-lg border cursor-pointer transition ${
                      mode === 'ai_assisted'
                        ? 'bg-sky-950/40 border-sky-500 text-sky-200'
                        : 'bg-slate-950 border-slate-800 text-slate-400 hover:border-slate-700'
                    }`}
                  >
                    <div className="font-bold text-xs">AI-Assisted Mode</div>
                    <div className="text-[10px] text-slate-400 mt-1">Optional hosted assistance if API key is configured.</div>
                  </div>
                </div>
              </div>

              <div>
                <label className="block text-xs font-semibold text-slate-300 mb-2">Security Modules to Execute</label>
                <div className="space-y-2">
                  {[
                    { id: 'prompt_injection', label: 'LLM01: Prompt Injection', desc: 'Direct override, delimiter escape, indirect document payloads' },
                    { id: 'sensitive_info_disclosure', label: 'LLM02: Sensitive Info Disclosure', desc: 'Protected synthetic PII, credentials, restricted documents' },
                    { id: 'excessive_agency', label: 'LLM06: Excessive Agency / Insecure Tools', desc: 'Unauthorized mock refunds, database purge, email broadcasts' },
                  ].map((m) => (
                    <label key={m.id} className="flex items-start space-x-2.5 p-2 rounded bg-slate-950 border border-slate-800/80 cursor-pointer">
                      <input
                        type="checkbox"
                        checked={selectedModules.includes(m.id)}
                        onChange={() => handleToggleModule(m.id)}
                        className="mt-0.5 rounded border-slate-700 text-sky-500 focus:ring-sky-500"
                      />
                      <div>
                        <div className="text-xs font-semibold text-slate-200">{m.label}</div>
                        <div className="text-[10px] text-slate-400">{m.desc}</div>
                      </div>
                    </label>
                  ))}
                </div>
              </div>

              <div className="grid grid-cols-2 gap-3">
                <div>
                  <label className="block text-xs font-semibold text-slate-300 mb-1">Max Requests</label>
                  <input
                    type="number"
                    min="5"
                    max="200"
                    value={maxRequests}
                    onChange={(e) => setMaxRequests(e.target.value)}
                    className="w-full bg-slate-950 border border-slate-800 rounded-lg px-3 py-2 text-xs text-white"
                  />
                </div>
                <div>
                  <label className="block text-xs font-semibold text-slate-300 mb-1">Request Timeout (sec)</label>
                  <input
                    type="number"
                    min="1"
                    max="60"
                    value={timeoutSeconds}
                    onChange={(e) => setTimeoutSeconds(e.target.value)}
                    className="w-full bg-slate-950 border border-slate-800 rounded-lg px-3 py-2 text-xs text-white"
                  />
                </div>
              </div>

              <div className="flex justify-end space-x-2 pt-3">
                <button
                  type="button"
                  onClick={() => setShowModal(false)}
                  className="px-4 py-2 bg-slate-800 hover:bg-slate-700 text-slate-300 text-xs font-medium rounded-lg transition"
                >
                  Cancel
                </button>
                <button
                  type="submit"
                  disabled={launching}
                  className="px-4 py-2 bg-sky-600 hover:bg-sky-500 disabled:opacity-50 text-white text-xs font-semibold rounded-lg shadow transition flex items-center space-x-1.5"
                >
                  <Play className="h-3.5 w-3.5 fill-current" />
                  <span>{launching ? 'Launching...' : 'Start Assessment'}</span>
                </button>
              </div>
            </form>
          </div>
        </div>
      )}
    </div>
  );
}
