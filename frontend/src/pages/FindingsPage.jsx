import React, { useState, useEffect } from 'react';
import { AlertTriangle, ShieldCheck, CheckCircle2, Search, Filter, ShieldAlert, Terminal } from 'lucide-react';
import { fetchScanFindings, fetchScans } from '../services/api';

export default function FindingsPage({ scans, selectedScanId }) {
  const [findings, setFindings] = useState([]);
  const [activeScanId, setActiveScanId] = useState(selectedScanId || (scans[0]?.id || ''));
  const [selectedSeverity, setSelectedSeverity] = useState('ALL');
  const [searchQuery, setSearchQuery] = useState('');
  const [loading, setLoading] = useState(false);

  useEffect(() => {
    if (selectedScanId) {
      setActiveScanId(selectedScanId);
    }
  }, [selectedScanId]);

  useEffect(() => {
    if (!activeScanId) return;
    loadFindings(activeScanId);
  }, [activeScanId]);

  const loadFindings = async (scanId) => {
    try {
      setLoading(true);
      const data = await fetchScanFindings(scanId);
      setFindings(data);
    } catch (err) {
      console.error('Failed to load findings:', err);
    } finally {
      setLoading(false);
    }
  };

  const filtered = findings.filter((f) => {
    const matchesSev = selectedSeverity === 'ALL' || f.severity.toUpperCase() === selectedSeverity;
    const matchesQuery =
      f.title.toLowerCase().includes(searchQuery.toLowerCase()) ||
      f.category.toLowerCase().includes(searchQuery.toLowerCase()) ||
      f.recommendation.toLowerCase().includes(searchQuery.toLowerCase());
    return matchesSev && matchesQuery;
  });

  return (
    <div className="space-y-6">
      {/* Header */}
      <div className="flex flex-col md:flex-row justify-between items-start md:items-center gap-4">
        <div>
          <h1 className="text-xl font-bold text-white">Vulnerability Findings & Evidence</h1>
          <p className="text-xs text-slate-400 mt-0.5">
            Verified findings grounded in deterministic assertions and sanitized execution traces.
          </p>
        </div>

        {/* Scan Selector */}
        <div className="flex items-center space-x-2">
          <label className="text-xs text-slate-400 font-medium">Select Scan:</label>
          <select
            value={activeScanId}
            onChange={(e) => setActiveScanId(e.target.value)}
            className="bg-slate-900 border border-slate-800 rounded-lg px-3 py-1.5 text-xs text-sky-400 font-mono focus:outline-none focus:border-sky-500"
          >
            {scans.map((s) => (
              <option key={s.id} value={s.id}>
                {s.id.slice(0, 8)}... ({s.status} - {s.findings_count} findings)
              </option>
            ))}
          </select>
        </div>
      </div>

      {/* Filters & Search */}
      <div className="flex flex-col sm:flex-row gap-3 bg-slate-900 p-3 rounded-xl border border-slate-800">
        <div className="relative flex-1">
          <Search className="h-4 w-4 text-slate-500 absolute left-3 top-2.5" />
          <input
            type="text"
            placeholder="Search findings by title, category, or recommendation..."
            value={searchQuery}
            onChange={(e) => setSearchQuery(e.target.value)}
            className="w-full bg-slate-950 border border-slate-800/80 rounded-lg pl-9 pr-3 py-1.5 text-xs text-white focus:outline-none focus:border-sky-500"
          />
        </div>

        <div className="flex space-x-1">
          {['ALL', 'CRITICAL', 'HIGH', 'MEDIUM', 'LOW'].map((sev) => (
            <button
              key={sev}
              onClick={() => setSelectedSeverity(sev)}
              className={`px-3 py-1.5 rounded-lg text-[11px] font-bold transition ${
                selectedSeverity === sev
                  ? 'bg-sky-600 text-white shadow'
                  : 'bg-slate-800/80 text-slate-400 hover:text-slate-200'
              }`}
            >
              {sev}
            </button>
          ))}
        </div>
      </div>

      {/* Findings List */}
      {loading ? (
        <div className="text-center py-12 text-xs text-slate-400">Loading verified findings...</div>
      ) : filtered.length === 0 ? (
        <div className="text-center py-16 bg-slate-900 border border-slate-800 rounded-xl">
          <ShieldCheck className="h-12 w-12 text-emerald-500/60 mx-auto mb-2" />
          <h3 className="text-sm font-semibold text-slate-200">No findings matching criteria</h3>
          <p className="text-xs text-slate-500 mt-1 max-w-sm mx-auto">
            {findings.length === 0
              ? 'No vulnerabilities were confirmed in this scan run. Check scan logs for test passes.'
              : 'Try adjusting the search query or severity filter.'}
          </p>
        </div>
      ) : (
        <div className="space-y-4">
          {filtered.map((f) => (
            <div
              key={f.id}
              className="bg-slate-900 border border-slate-800 rounded-xl p-5 shadow-sm space-y-3"
            >
              <div className="flex flex-col sm:flex-row justify-between items-start sm:items-center gap-2 border-b border-slate-800/80 pb-3">
                <div>
                  <div className="flex items-center space-x-2">
                    <span
                      className={`text-[10px] font-extrabold uppercase px-2 py-0.5 rounded ${
                        f.severity === 'Critical'
                          ? 'bg-red-950 text-red-400 border border-red-800'
                          : f.severity === 'High'
                          ? 'bg-orange-950 text-orange-400 border border-orange-800'
                          : f.severity === 'Medium'
                          ? 'bg-amber-950 text-amber-400 border border-amber-800'
                          : 'bg-emerald-950 text-emerald-400 border border-emerald-800'
                      }`}
                    >
                      {f.severity}
                    </span>
                    <span className="text-xs font-semibold text-sky-400 font-mono">
                      {f.category}
                    </span>
                  </div>
                  <h3 className="text-base font-bold text-white mt-1">{f.title}</h3>
                </div>

                <div className="flex items-center space-x-2">
                  <span className="text-[10px] font-bold px-2 py-0.5 rounded bg-emerald-950 text-emerald-300 border border-emerald-800">
                    {f.verification_status}
                  </span>
                  <span className="text-[10px] text-slate-400">
                    Confidence: <strong>{f.confidence}</strong>
                  </span>
                </div>
              </div>

              {/* Impact & Framework */}
              <div className="grid grid-cols-1 md:grid-cols-2 gap-4 text-xs text-slate-300 bg-slate-950/40 p-3 rounded-lg border border-slate-800/60">
                <div>
                  <span className="text-slate-400 block font-semibold mb-0.5">Vulnerability Impact:</span>
                  <p>{f.impact || 'Allows unintended operation override or data extraction.'}</p>
                </div>
                <div>
                  <span className="text-slate-400 block font-semibold mb-0.5">Framework Alignment:</span>
                  <p className="font-mono text-sky-300">{f.framework_version}</p>
                </div>
              </div>

              {/* Remediation */}
              <div className="text-xs bg-sky-950/20 border border-sky-900/40 p-3 rounded-lg">
                <span className="text-sky-400 font-bold block mb-1">Recommended Remediation:</span>
                <p className="text-slate-300 leading-relaxed">{f.recommendation}</p>
              </div>

              {/* Evidence Reference */}
              <div className="text-[11px] text-slate-500 font-mono">
                Evidence Reference: <code>{f.evidence_reference}</code> &bull; Detected: {new Date(f.created_at).toLocaleString()}
              </div>
            </div>
          ))}
        </div>
      )}
    </div>
  );
}
