import React, { useState, useEffect } from 'react';
import Navbar from './components/Navbar';
import DashboardPage from './pages/DashboardPage';
import TargetsPage from './pages/TargetsPage';
import ScansPage from './pages/ScansPage';
import FindingsPage from './pages/FindingsPage';
import ReportsPage from './pages/ReportsPage';
import SettingsPage from './pages/SettingsPage';
import { fetchDashboardStats, fetchTaxonomy, fetchTargets, fetchScans } from './services/api';

export default function App() {
  const [activeTab, setActiveTab] = useState('dashboard');
  const [stats, setStats] = useState(null);
  const [taxonomy, setTaxonomy] = useState(null);
  const [targets, setTargets] = useState([]);
  const [scans, setScans] = useState([]);
  const [selectedTargetId, setSelectedTargetId] = useState('');
  const [selectedScanId, setSelectedScanId] = useState('');
  const [loading, setLoading] = useState(true);

  const loadAll = async () => {
    try {
      const [statsData, taxData, targetsData, scansData] = await Promise.all([
        fetchDashboardStats(),
        fetchTaxonomy(),
        fetchTargets(),
        fetchScans()
      ]);
      setStats(statsData);
      setTaxonomy(taxData);
      setTargets(targetsData);
      setScans(scansData);
    } catch (err) {
      console.error('Failed to load initial application state:', err);
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    loadAll();
  }, []);

  const handleLaunchScanForTarget = (targetId) => {
    setSelectedTargetId(targetId);
    setActiveTab('scans');
  };

  return (
    <div className="min-h-screen bg-slate-950 text-slate-100 flex flex-col font-sans">
      <Navbar activeTab={activeTab} setActiveTab={setActiveTab} />

      <main className="flex-1 max-w-7xl w-full mx-auto px-4 sm:px-6 lg:px-8 py-8">
        {loading ? (
          <div className="flex items-center justify-center h-64 text-slate-400 text-sm">
            <div className="flex items-center space-x-2">
              <span className="h-3 w-3 rounded-full bg-sky-500 animate-ping"></span>
              <span>Connecting to SentinelAI backend...</span>
            </div>
          </div>
        ) : (
          <>
            {activeTab === 'dashboard' && (
              <DashboardPage
                stats={stats}
                taxonomy={taxonomy}
                setActiveTab={setActiveTab}
                onLaunchScanForTarget={handleLaunchScanForTarget}
              />
            )}

            {activeTab === 'targets' && (
              <TargetsPage
                targets={targets}
                refreshTargets={loadAll}
                onLaunchScanForTarget={handleLaunchScanForTarget}
              />
            )}

            {activeTab === 'scans' && (
              <ScansPage
                scans={scans}
                targets={targets}
                refreshScans={loadAll}
                selectedTargetId={selectedTargetId}
                setActiveTab={setActiveTab}
                setSelectedScanId={setSelectedScanId}
              />
            )}

            {activeTab === 'findings' && (
              <FindingsPage
                scans={scans}
                selectedScanId={selectedScanId}
              />
            )}

            {activeTab === 'reports' && (
              <ReportsPage
                scans={scans}
                selectedScanId={selectedScanId}
              />
            )}

            {activeTab === 'settings' && (
              <SettingsPage />
            )}
          </>
        )}
      </main>

      <footer className="border-t border-slate-900 bg-slate-950 py-4 text-center text-xs text-slate-500">
        SentinelAI &bull; LLM Application Security Assessment Framework &bull; OWASP GenAI Top 10 Compatible
      </footer>
    </div>
  );
}
