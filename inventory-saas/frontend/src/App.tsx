import React, { useEffect, useState } from 'react'
import { createTenant, listTenants, uploadExcel, calculate, getResults } from './services/api'
import Charts from './components/Charts'
import InventoryTable from './components/InventoryTable'

export default function App() {
  const [tenants, setTenants] = useState<any[]>([])
  const [tenantId, setTenantId] = useState<string>('')
  const [tenantName, setTenantName] = useState<string>('')
  const [file, setFile] = useState<File | null>(null)
  const [importId, setImportId] = useState<string>('')
  const [results, setResults] = useState<any | null>(null)
  const [status, setStatus] = useState<string>('')

  async function refreshTenants() {
    const t = await listTenants()
    setTenants(t)
    if (!tenantId && t.length) setTenantId(t[0].id)
  }

  useEffect(() => { refreshTenants() }, [])

  async function onCreateTenant() {
    if (!tenantName.trim()) return
    const t = await createTenant(tenantName.trim())
    setTenantName('')
    await refreshTenants()
    setTenantId(t.id)
  }

  async function onUpload() {
    if (!file || !tenantId) return
    setStatus('Upload...')
    const res = await uploadExcel(tenantId, file)
    setImportId(res.import_id)
    setStatus(`Importé: ${res.rows} lignes`)
  }

  async function onCalculate() {
    if (!importId) return
    setStatus('Calcul...')
    await calculate(importId)
    const r = await getResults(importId)
    setResults(r)
    setStatus('Résultats prêts')
  }

  return (
    <div style={{ fontFamily: 'system-ui', padding: 24, maxWidth: 1100, margin: '0 auto' }}>
      <h1>Inventory SaaS — MVP</h1>
      <p style={{ color: '#444' }}>Import Excel (details A→AH) → Calcul ABC / Min-Max → Tableaux + Graphiques</p>

      <section style={{ display: 'flex', gap: 16, flexWrap: 'wrap', alignItems: 'flex-end' }}>
        <div>
          <label>Tenant (client)</label><br/>
          <select value={tenantId} onChange={e => setTenantId(e.target.value)}>
            {tenants.map(t => <option key={t.id} value={t.id}>{t.name}</option>)}
          </select>
        </div>
        <div>
          <label>Nouveau tenant</label><br/>
          <input value={tenantName} onChange={e => setTenantName(e.target.value)} placeholder='Nom client' />
          <button onClick={onCreateTenant} style={{ marginLeft: 8 }}>Créer</button>
        </div>
      </section>

      <hr style={{ margin: '18px 0' }} />

      <section style={{ display: 'flex', gap: 12, alignItems: 'center', flexWrap: 'wrap' }}>
        <input type='file' accept='.xlsx,.xlsm' onChange={e => setFile(e.target.files?.[0] ?? null)} />
        <button onClick={onUpload} disabled={!file || !tenantId}>Uploader</button>
        <button onClick={onCalculate} disabled={!importId}>Calculer</button>
        <span style={{ color: '#2b6' }}>{status}</span>
      </section>

      {results?.tables?.summary && (
        <section style={{ marginTop: 18 }}>
          <h2>Résumé</h2>
          <pre style={{ background: '#f6f6f6', padding: 12 }}>{JSON.stringify(results.tables.summary, null, 2)}</pre>
        </section>
      )}

      {results?.tables?.items && (
        <section style={{ marginTop: 18 }}>
          <h2>Tableau (équivalent Options)</h2>
          <InventoryTable data={results.tables.items} />
        </section>
      )}

      {results?.charts && (
        <section style={{ marginTop: 18 }}>
          <h2>Graphiques</h2>
          <Charts charts={results.charts} />
        </section>
      )}

      <footer style={{ marginTop: 28, color: '#666', fontSize: 12 }}>
        MVP généré — moteur extensible pour coller 1:1 la logique VBA.
      </footer>
    </div>
  )
}
