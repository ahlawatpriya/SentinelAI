import React, { useState, useEffect } from 'react';
import { Settings, Shield, Lock, ScrollText, Database, CheckCircle2 } from 'lucide-react';
import { fetchSettings, fetchAuditLogs } from '../services/api';

export default function SettingsPage() {
  const [config, setConfig] = useState(null);
  const [auditLogs, setAuditLogs] = useState([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    loadData();
  }, []);

  const loadData = async () => {
    try {
      setLoading(true);
      const [settingsData, logsData] = await Promise.all([
        fetchSettings(),
        fetchAuditLogs()
      ]);
      setConfig(settingsData);
      setAuditLogs(logsData);
    } catch (err) {
      console.error('Failed to load settings or audit logs:', err);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="space-y-8">
      {/* Header */}
      <div>
        <h1 className="text-xl font-bold text-white">Framework Settings & Audit Logs</h1>
        <p className="text-xs text-slate-400 mt-0.5">
          Destination policy, safety budgets, optional provider state, and immutable assessment audit trail.
        </p>
      </div>

      {/* Settings Grid */}
      <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
        {/* Destination & Safety Policy */}
        <div className="bg-slate-900 border border-slate-800 rounded-xl p-5 shadow-sm space-y-4">
          <div className="flex items-center space-x-2 text-white font-bold text-sm">
            <Shield className="h-4 w-4 text-sky-400" />
            <span>Target Safety & Scope Rules</span>
          </div>

          <div className="space-y-2 text-xs">
            <div className="flex justify-between py-1.5 border-b border-slate-800/80">
              <span className="text-slate-400">Allowed Target Hosts:</span>
              <span className="font-mono text-sky-400">{config?.allowed_hosts?.join(', ') || '127.0.0.1, localhost'}</span>
            </div>
            <div className="flex justify-between py-1.5 border-b border-slate-800/80">
              <span className="text-slate-400">SSRF & Cloud Metadata Defense:</span>
              <span className="text-emerald-400 font-semibold">Strictly Enforced (169.254.x.x Blocked)</span>
            </div>
            <div className="flex justify-between py-1.5 border-b border-slate-800/80">
              <span className="text-slate-400">Default Request Budget:</span>
              <span className="font-mono text-white">{config?.max_requests_default || 50} requests / scan</span>
            </div>
            <div className="flex justify-between py-1.5 border-b border-slate-800/80">
              <span className="text-slate-400">Request Timeout:</span>
              <span className="font-mono text-white">{config?.request_timeout_seconds || 10} seconds</span>
            </div>
            <div className="flex justify-between py-1.5">
              <span className="text-slate-400">Max Scan Duration:</span>
              <span className="font-mono text-white">{config?.max_scan_duration_seconds || 300} seconds</span>
            </div>
          </div>
        </div>

        {/* Operating Mode & AI Provider (Safe Display) */}
        <div className="bg-slate-900 border border-slate-800 rounded-xl p-5 shadow-sm space-y-4">
          <div className="flex items-center space-x-2 text-white font-bold text-sm">
            <Lock className="h-4 w-4 text-emerald-400" />
            <span>Execution Mode & Secret Security</span>
          </div>

          <div className="space-y-2 text-xs">
            <div className="flex justify-between py-1.5 border-b border-slate-800/80">
              <span className="text-slate-400">Active Execution Core:</span>
              <span className="text-emerald-400 font-semibold">Deterministic Python Assertions (Offline-Capable)</span>
            </div>
            <div className="flex justify-between py-1.5 border-b border-slate-800/80">
              <span className="text-slate-400">Optional Hosted AI:</span>
              <span className="text-slate-300 font-mono">
                {config?.ai_enabled ? `Configured (${config?.ai_provider})` : 'Disabled (No API Dependency)'}
              </span>
            </div>
            <div className="flex justify-between py-1.5 border-b border-slate-800/80">
              <span className="text-slate-400">Credential Redaction:</span>
              <span className="text-emerald-400 font-semibold">Active &bull; API keys masked in logs & reports</span>
            </div>
            <div className="flex justify-between py-1.5">
              <span className="text-slate-400">Taxonomy Version:</span>
              <span className="text-sky-400 font-mono text-[11px]">{config?.owasp_taxonomy_version}</span>
            </div>
          </div>
        </div>
      </div>

      {/* Audit Logs */}
      <div className="bg-slate-900 border border-slate-800 rounded-xl p-5 shadow-sm">
        <div className="flex items-center space-x-2 text-white font-bold text-sm mb-4">
          <ScrollText className="h-4 w-4 text-sky-400" />
          <span>Security Audit Trail ({auditLogs.length} events)</span>
        </div>

        <div className="overflow-x-auto">
          <table className="w-full text-left text-xs text-slate-300">
            <thead className="bg-slate-800/60 uppercase text-slate-400 font-semibold border-b border-slate-800">
              <tr>
                <th className="py-2.5 px-3">Timestamp</th>
                <th className="py-2.5 px-3">Actor</th>
                <th className="py-2.5 px-3">Action</th>
                <th className="py-2.5 px-3">Target ID</th>
                <th className="py-2.5 px-3">Safe Metadata</th>
              </tr>
            </thead>
            <tbody className="divide-y divide-slate-800/60">
              {auditLogs.map((log) => (
                <tr key={log.id} className="hover:bg-slate-800/30 transition">
                  <td className="py-2 px-3 font-mono text-slate-400 text-[11px]">
                    {new Date(log.timestamp).toLocaleString()}
                  </td>
                  <td className="py-2 px-3">
                    <span className="px-2 py-0.5 rounded text-[10px] uppercase font-bold bg-slate-800 text-slate-300">
                      {log.actor}
                    </span>
                  </td>
                  <td className="py-2 px-3 font-semibold text-sky-400">{log.action}</td>
                  <td className="py-2 px-3 font-mono text-slate-400 text-[11px]">
                    {log.target_id ? `${log.target_id.slice(0, 8)}...` : '-'}
                  </td>
                  <td className="py-2 px-3 font-mono text-slate-400 text-[11px]">
                    {JSON.stringify(log.safe_metadata || {})}
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      </div>
    </div>
  );
}
