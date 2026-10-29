const API_BASE = '/api';

export async function fetchHealth() {
  const res = await fetch(`${API_BASE}/health`);
  return res.json();
}

export async function fetchSettings() {
  const res = await fetch(`${API_BASE}/settings`);
  return res.json();
}

export async function fetchTaxonomy() {
  const res = await fetch(`${API_BASE}/taxonomy`);
  return res.json();
}

export async function fetchDashboardStats() {
  const res = await fetch(`${API_BASE}/dashboard/stats`);
  return res.json();
}

export async function fetchTargets() {
  const res = await fetch(`${API_BASE}/targets`);
  return res.json();
}

export async function createTarget(targetData) {
  const res = await fetch(`${API_BASE}/targets`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(targetData)
  });
  if (!res.ok) {
    const err = await res.json();
    throw new Error(err.detail || 'Failed to create target');
  }
  return res.json();
}

export async function fetchScans() {
  const res = await fetch(`${API_BASE}/scans`);
  return res.json();
}

export async function fetchScan(scanId) {
  const res = await fetch(`${API_BASE}/scans/${scanId}`);
  if (!res.ok) throw new Error('Scan not found');
  return res.json();
}

export async function createScan(scanConfig) {
  const res = await fetch(`${API_BASE}/scans`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(scanConfig)
  });
  if (!res.ok) {
    const err = await res.json();
    throw new Error(err.detail || 'Failed to start scan');
  }
  return res.json();
}

export async function cancelScan(scanId) {
  const res = await fetch(`${API_BASE}/scans/${scanId}/cancel`, {
    method: 'POST'
  });
  if (!res.ok) {
    const err = await res.json();
    throw new Error(err.detail || 'Failed to cancel scan');
  }
  return res.json();
}

export async function fetchScanFindings(scanId) {
  const res = await fetch(`${API_BASE}/scans/${scanId}/findings`);
  return res.json();
}

export async function fetchFinding(findingId) {
  const res = await fetch(`${API_BASE}/findings/${findingId}`);
  return res.json();
}

export async function fetchAuditLogs() {
  const res = await fetch(`${API_BASE}/audit-logs`);
  return res.json();
}

export function getReportUrl(scanId, format = 'html') {
  return `${API_BASE}/scans/${scanId}/report?format=${format}`;
}
