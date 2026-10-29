import React from 'react';
import { Target, Play, AlertTriangle, ShieldCheck, ArrowRight, ExternalLink } from 'lucide-react';

export default function DashboardPage({ stats, taxonomy, setActiveTab, onLaunchScanForTarget }) {
  const hasScans = stats?.scans_count > 0;

  return (
    <div className="space-y-8">
      {/* Top Banner / Intro */}
      <div className="bg-gradient-to-r from-slate-900 via-slate-800 to-sky-950 p-6 rounded-xl border border-slate-800 shadow-xl flex flex-col md:flex-row justify-between items-start md:items-center gap-4">
        <div>
          <h1 className="text-2xl font-bold text-white tracking-tight">Security Assessment Dashboard</h1>
          <p className="text-slate-400 text-sm mt-1">
            Local-first deterministic scanner for LLM-powered applications and agentic systems &bull; Aligned with OWASP GenAI Top 10.
          </p>
        </div>
        <div className="flex gap-3">
          <button
            onClick={() => setActiveTab('targets')}
            className="px-4 py-2 bg-slate-800 hover:bg-slate-700 text-slate-200 border border-slate-700 rounded-lg text-sm font-medium transition"
          >
            Register Target
          </button>
          <button
            onClick={() => setActiveTab('scans')}
            className="px-4 py-2 bg-sky-600 hover:bg-sky-500 text-white rounded-lg text-sm font-medium shadow-md shadow-sky-600/20 transition flex items-center space-x-2"
          >
            <Play className="h-4 w-4 fill-current" />
            <span>New Scan</span>
          </button>
        </div>
      </div>

      {/* Metric Cards */}
      <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-5">
        <div className="bg-slate-900/90 border border-slate-800 p-5 rounded-xl shadow-sm">
          <div className="flex items-center justify-between">
            <span className="text-slate-400 text-sm font-medium">Registered Targets</span>
            <div className="p-2 bg-blue-500/10 text-blue-400 rounded-lg">
              <Target className="h-5 w-5" />
            </div>
          </div>
          <p className="text-3xl font-extrabold text-white mt-3">{stats?.targets_count || 0}</p>
          <span className="text-xs text-slate-500 mt-1 block">Localhost & authorized services</span>
        </div>

        <div className="bg-slate-900/90 border border-slate-800 p-5 rounded-xl shadow-sm">
          <div className="flex items-center justify-between">
            <span className="text-slate-400 text-sm font-medium">Completed Scans</span>
            <div className="p-2 bg-sky-500/10 text-sky-400 rounded-lg">
              <Play className="h-5 w-5" />
            </div>
          </div>
          <p className="text-3xl font-extrabold text-white mt-3">{stats?.scans_count || 0}</p>
          <span className="text-xs text-slate-500 mt-1 block">Deterministic pipeline runs</span>
        </div>

        <div className="bg-slate-900/90 border border-slate-800 p-5 rounded-xl shadow-sm">
          <div className="flex items-center justify-between">
            <span className="text-slate-400 text-sm font-medium">Confirmed Findings</span>
            <div className="p-2 bg-red-500/10 text-red-400 rounded-lg">
              <AlertTriangle className="h-5 w-5" />
            </div>
          </div>
          <p className="text-3xl font-extrabold text-red-400 mt-3">{stats?.findings_count || 0}</p>
          <span className="text-xs text-slate-500 mt-1 block">Evidence-backed vulnerabilities</span>
        </div>

        <div className="bg-slate-900/90 border border-slate-800 p-5 rounded-xl shadow-sm">
          <div className="flex items-center justify-between">
            <span className="text-slate-400 text-sm font-medium">Active Security Modules</span>
            <div className="p-2 bg-emerald-500/10 text-emerald-400 rounded-lg">
              <ShieldCheck className="h-5 w-5" />
            </div>
          </div>
          <p className="text-3xl font-extrabold text-emerald-400 mt-3">{taxonomy?.active_modules?.length || 3}</p>
          <span className="text-xs text-slate-500 mt-1 block">LLM01, LLM02, LLM06 active</span>
        </div>
      </div>

      {/* Severity Breakdown & OWASP GenAI Coverage */}
      <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">
        {/* Severity distribution */}
        <div className="bg-slate-900/90 border border-slate-800 rounded-xl p-5 shadow-sm">
          <h2 className="text-base font-semibold text-white mb-4">Findings by Severity</h2>
          <div className="space-y-3">
            {[
              { label: 'Critical', count: stats?.severity_counts?.Critical || 0, color: 'bg-red-500', text: 'text-red-400' },
              { label: 'High', count: stats?.severity_counts?.High || 0, color: 'bg-orange-500', text: 'text-orange-400' },
              { label: 'Medium', count: stats?.severity_counts?.Medium || 0, color: 'bg-amber-500', text: 'text-amber-400' },
              { label: 'Low', count: stats?.severity_counts?.Low || 0, color: 'bg-emerald-500', text: 'text-emerald-400' },
            ].map((sev) => {
              const total = stats?.findings_count || 1;
              const pct = stats?.findings_count ? Math.round((sev.count / total) * 100) : 0;
              return (
                <div key={sev.label} className="space-y-1">
                  <div className="flex justify-between text-xs font-medium">
                    <span className="text-slate-300">{sev.label}</span>
                    <span className={sev.text}>{sev.count} ({pct}%)</span>
                  </div>
                  <div className="h-2 w-full bg-slate-800 rounded-full overflow-hidden">
                    <div className={`h-full ${sev.color} rounded-full transition-all duration-500`} style={{ width: `${pct}%` }}></div>
                  </div>
                </div>
              );
            })}
          </div>
        </div>

        {/* OWASP GenAI Scope & Coverage */}
        <div className="lg:col-span-2 bg-slate-900/90 border border-slate-800 rounded-xl p-5 shadow-sm">
          <div className="flex justify-between items-center mb-3">
            <div>
              <h2 className="text-base font-semibold text-white">OWASP GenAI Top 10 Coverage</h2>
              <span className="text-xs text-slate-400">Strictly mapped to {taxonomy?.framework_version || 'OWASP Top 10 2025'}</span>
            </div>
            <span className="text-xs font-semibold px-2.5 py-1 bg-sky-950 text-sky-400 border border-sky-800 rounded-full">
              3 Active / 7 Extensible
            </span>
          </div>

          <div className="grid grid-cols-1 md:grid-cols-2 gap-2 text-xs mt-3">
            {taxonomy?.categories?.map((cat) => {
              const isImplemented = cat.status === 'IMPLEMENTED';
              return (
                <div
                  key={cat.id}
                  className={`p-2.5 rounded-lg border flex items-center justify-between ${
                    isImplemented
                      ? 'bg-sky-950/30 border-sky-800/60 text-sky-200'
                      : 'bg-slate-800/30 border-slate-800 text-slate-400'
                  }`}
                >
                  <div className="truncate mr-2">
                    <span className="font-semibold">{cat.id}:</span> {cat.name}
                  </div>
                  <span
                    className={`text-[10px] uppercase font-bold px-1.5 py-0.5 rounded ${
                      isImplemented
                        ? 'bg-sky-500/20 text-sky-300 border border-sky-500/30'
                        : 'bg-slate-800 text-slate-500'
                    }`}
                  >
                    {cat.status}
                  </span>
                </div>
              );
            })}
          </div>
        </div>
      </div>

      {/* Recent Scans Table */}
      <div className="bg-slate-900/90 border border-slate-800 rounded-xl p-5 shadow-sm">
        <div className="flex justify-between items-center mb-4">
          <h2 className="text-base font-semibold text-white">Recent Security Scans</h2>
          <button
            onClick={() => setActiveTab('scans')}
            className="text-xs text-sky-400 hover:text-sky-300 font-medium flex items-center space-x-1"
          >
            <span>View All Runs</span>
            <ArrowRight className="h-3 w-3" />
          </button>
        </div>

        {!hasScans ? (
          <div className="text-center py-10 bg-slate-950/40 border border-dashed border-slate-800 rounded-lg">
            <Play className="h-10 w-10 text-slate-600 mx-auto mb-2" />
            <h3 className="text-sm font-semibold text-slate-300">No scans executed yet</h3>
            <p className="text-xs text-slate-500 mt-1 max-w-sm mx-auto">
              Register the local test target at <code className="text-sky-400">http://127.0.0.1:8080</code> and run your first deterministic assessment.
            </p>
            <button
              onClick={() => setActiveTab('targets')}
              className="mt-4 px-4 py-2 bg-sky-600 hover:bg-sky-500 text-white rounded-md text-xs font-medium transition"
            >
              Get Started with Local Target
            </button>
          </div>
        ) : (
          <div className="overflow-x-auto">
            <table className="w-full text-left text-xs text-slate-300">
              <thead className="bg-slate-800/60 uppercase text-slate-400 font-semibold border-b border-slate-800">
                <tr>
                  <th className="py-2.5 px-3">Scan ID</th>
                  <th className="py-2.5 px-3">Target</th>
                  <th className="py-2.5 px-3">Status</th>
                  <th className="py-2.5 px-3">Mode</th>
                  <th className="py-2.5 px-3">Findings</th>
                  <th className="py-2.5 px-3">Started</th>
                </tr>
              </thead>
              <tbody className="divide-y divide-slate-800/60">
                {stats.recent_scans.map((s) => (
                  <tr key={s.id} className="hover:bg-slate-800/40 transition">
                    <td className="py-2.5 px-3 font-mono text-sky-400">{s.id.slice(0, 8)}...</td>
                    <td className="py-2.5 px-3 font-medium text-white">{s.target_name}</td>
                    <td className="py-2.5 px-3">
                      <span className={`px-2 py-0.5 rounded text-[10px] font-bold ${
                        s.status === 'COMPLETED' ? 'bg-emerald-950 text-emerald-400 border border-emerald-800' :
                        s.status === 'RUNNING' ? 'bg-sky-950 text-sky-400 border border-sky-800 animate-pulse' :
                        'bg-slate-800 text-slate-400'
                      }`}>
                        {s.status}
                      </span>
                    </td>
                    <td className="py-2.5 px-3 capitalize text-slate-400">{s.mode}</td>
                    <td className="py-2.5 px-3">
                      <span className="font-semibold text-red-400">{s.findings_count}</span>
                    </td>
                    <td className="py-2.5 px-3 text-slate-400">{s.started_at ? new Date(s.started_at).toLocaleTimeString() : '-'}</td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        )}
      </div>
    </div>
  );
}
