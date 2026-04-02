import React from 'react'
import {
  Chart as ChartJS,
  CategoryScale,
  LinearScale,
  BarElement,
  PointElement,
  LineElement,
  Tooltip,
  Legend,
} from 'chart.js'
import { Bar, Line } from 'react-chartjs-2'

ChartJS.register(CategoryScale, LinearScale, BarElement, PointElement, LineElement, Tooltip, Legend)

type Props = { charts: any }

export default function Charts({ charts }: Props) {
  const pareto = charts.pareto
  const coverage = charts.coverage

  const paretoBar = {
    labels: pareto.labels,
    datasets: [{ label: 'Valeur annuelle', data: pareto.annual_value, backgroundColor: 'rgba(54, 162, 235, 0.5)' }]
  }

  const paretoLine = {
    labels: pareto.labels,
    datasets: [{ label: '% cumulé', data: pareto.cumulative_pct, borderColor: 'rgba(255, 99, 132, 1)', backgroundColor: 'rgba(255, 99, 132, 0.2)' }]
  }

  const covBar = {
    labels: coverage.labels,
    datasets: [{ label: 'Couverture (mois)', data: coverage.coverage_months, backgroundColor: 'rgba(75, 192, 192, 0.5)' }]
  }

  return (
    <div style={{ display: 'grid', gridTemplateColumns: '1fr', gap: 18 }}>
      <div>
        <h3>Pareto ABC (valeur)</h3>
        <Bar data={paretoBar} />
        <Line data={paretoLine} />
      </div>
      <div>
        <h3>Couverture</h3>
        <Bar data={covBar} />
      </div>
    </div>
  )
}
