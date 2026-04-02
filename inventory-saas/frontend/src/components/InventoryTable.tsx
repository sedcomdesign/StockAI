import React from 'react'

type Props = { data: any[] }

export default function InventoryTable({ data }: Props) {
  const cols = ['sku','abc','on_hand','unit_cost','avg_monthly','coverage_months','safety_stock','reorder_point','stock_min','stock_max']
  return (
    <div style={{ overflowX: 'auto' }}>
      <table style={{ borderCollapse: 'collapse', width: '100%' }}>
        <thead>
          <tr>
            {cols.map(c => (
              <th key={c} style={{ textAlign: 'left', padding: 8, borderBottom: '1px solid #ddd' }}>{c}</th>
            ))}
          </tr>
        </thead>
        <tbody>
          {data.slice(0, 200).map((row, idx) => (
            <tr key={row.sku + idx}>
              {cols.map(c => (
                <td key={c} style={{ padding: 8, borderBottom: '1px solid #f0f0f0' }}>
                  {typeof row[c] === 'number' ? row[c].toFixed(2) : String(row[c] ?? '')}
                </td>
              ))}
            </tr>
          ))}
        </tbody>
      </table>
      {data.length > 200 && <div style={{ color: '#777', marginTop: 6 }}>Affichage limité à 200 lignes (MVP).</div>}
    </div>
  )
}
