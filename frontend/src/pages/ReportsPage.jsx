import React, { useState } from 'react';
import { FileText, Download, Printer, ExternalLink } from 'lucide-react';
import { getReportUrl } from '../services/api';

export default function ReportsPage({ scans, selectedScanId }) {
  const [activeScanId, setActiveScanId] = useState(selectedScanId || (scans[0]?.id || ''));

  const reportHtmlUrl = activeScanId ? getReportUrl(activeScanId, 'html') : '';
  const reportJsonUrl = activeScanId ? getReportUrl(activeScanId, 'json') : '';

  return (
    <div className="space-y-6">
      {/* Header */}
      <div className="flex flex-col md:flex-row justify-between items-start md:items-center gap-4">
        <div>
          <h1 className="text-xl font-bold text-white">Assessment Reports & Exports</h1>
          <p className="text-xs text-slate-400 mt-0.5">
            Export audit-ready HTML and JSON reports backed by verified test execution evidence.
          </p>
        </div>

        {/* Scan Selector & Action Buttons */}
        <div className="flex flex-wrap items-center gap-2">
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

          {activeScanId && (
            <>
              <a
                href={reportJsonUrl}
                download={`sentinelai_scan_${activeScanId}.json`}
                className="px-3 py-1.5 bg-slate-800 hover:bg-slate-700 text-slate-200 border border-slate-700 rounded-lg text-xs font-semibold flex items-center space-x-1.5 transition"
              >
                <Download className="h-3.5 w-3.5" />
                <span>Export JSON</span>
              </a>

              <a
                href={reportHtmlUrl}
                target="_blank"
                rel="noreferrer"
                className="px-3 py-1.5 bg-sky-600 hover:bg-sky-500 text-white rounded-lg text-xs font-semibold flex items-center space-x-1.5 shadow transition"
              >
                <ExternalLink className="h-3.5 w-3.5" />
                <span>Open Clean HTML</span>
              </a>
            </>
          )}
        </div>
      </div>

      {/* Embedded Report Frame */}
      {!activeScanId ? (
        <div className="text-center py-16 bg-slate-900 border border-slate-800 rounded-xl">
          <FileText className="h-10 w-10 text-slate-600 mx-auto mb-2" />
          <h3 className="text-sm font-semibold text-slate-300">No scan selected</h3>
          <p className="text-xs text-slate-500 mt-1">Please launch a scan first to view generated reports.</p>
        </div>
      ) : (
        <div className="bg-slate-900 border border-slate-800 rounded-xl overflow-hidden shadow-xl">
          <div className="bg-slate-800/80 px-4 py-2 border-b border-slate-700 flex justify-between items-center text-xs text-slate-300">
            <span>Report Viewer &bull; Scan ID: <code className="text-sky-400">{activeScanId}</code></span>
            <span className="text-[11px] text-slate-400">Print to PDF via browser dialog</span>
          </div>
          <iframe
            src={reportHtmlUrl}
            title="Assessment Report"
            className="w-full h-[750px] bg-white border-0"
          />
        </div>
      )}
    </div>
  );
}
