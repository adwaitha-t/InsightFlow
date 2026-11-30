
import { useState } from 'react'
import './App.css'

function App() {
  const [analytics, setAnalytics] = useState(null)
  const [uploading, setUploading] = useState(false)
  const [message, setMessage] = useState('')
  const [isError, setIsError] = useState(false)

  const formatNumber = (value) => {
    const number = Number(value)

    if (value === null || value === undefined || !Number.isFinite(number)) {
      return '—'
    }

    return number.toLocaleString('en-IN', {
      maximumFractionDigits: 2
    })
  }

  const handleFileUpload = async (event) => {
    const file = event.target.files[0]

    if (!file) return

    const formData = new FormData()
    formData.append('file', file)

    setUploading(true)
    setMessage('')
    setIsError(false)

    try {
      const response = await fetch('http://127.0.0.1:8000/upload', {
        method: 'POST',
        body: formData
      })

      const data = await response.json()

      if (!response.ok) {
        throw new Error(data.detail || 'Upload failed')
      }

      setAnalytics(data)
      setMessage(`${file.name} uploaded successfully!`)
      setIsError(false)

    } catch (error) {
      setMessage(error.message || 'Something went wrong. Please try again.')
      setIsError(true)

    } finally {
      setUploading(false)
      event.target.value = ''
    }
  }

  const kpis = [
    {
      title: 'Total Sales',
      value: analytics ? formatNumber(analytics.total_sales) : '—',
      description: 'Total revenue generated',
      icon: '₹'
    },
    {
      title: 'Total Profit',
      value: analytics ? formatNumber(analytics.total_profit) : '—',
      description: 'Overall profit',
      icon: '↗'
    },
    {
      title: 'Total Records',
      value: analytics ? formatNumber(analytics.total_records) : '—',
      description: 'Records analyzed',
      icon: '#'
    },
    {
      title: 'Average Sales',
      value: analytics ? formatNumber(analytics.average_sales) : '—',
      description: 'Average sales value',
      icon: '◉'
    }
  ]

  return (
    <div className="app-container">
      <aside className="sidebar">
        <div className="brand">
          <div className="brand-icon">IF</div>
          <h2>InsightFlow</h2>
        </div>

        <p className="menu-label">WORKSPACE</p>

        <nav>
          <a className="nav-link active" href="#overview">
            ▦ Dashboard
          </a>
          <a className="nav-link" href="#analytics">
            ◷ Analytics
          </a>
          <a className="nav-link" href="#upload">
            ⇧ Upload Data
          </a>
        </nav>

        <div className="sidebar-bottom">
          <div className="profile">
            <div className="avatar">A</div>
            <div>
              <strong>Admin User</strong>
              <span>Workspace Owner</span>
            </div>
          </div>
        </div>
      </aside>

      <main className="main-content" id="overview">
        <header className="topbar">
          <div>
            <p className="breadcrumb">Workspace / Dashboard</p>
            <h1>Dashboard Overview</h1>
            <p className="subtitle">
              Upload your dataset and explore key business metrics.
            </p>
          </div>

          <label className="upload-button" id="upload">
            {uploading ? 'Uploading...' : '+ Upload Dataset'}
            <input
              type="file"
              accept=".csv,.xlsx"
              onChange={handleFileUpload}
              disabled={uploading}
            />
          </label>
        </header>

        {message && (
          <div className={`upload-message ${isError ? 'error' : 'success'}`}>
            {message}
          </div>
        )}

        <section className="kpi-grid" id="analytics">
          {kpis.map((kpi) => (
            <div className="kpi-card" key={kpi.title}>
              <div className="kpi-top">
                <p>{kpi.title}</p>
                <div className="kpi-icon">{kpi.icon}</div>
              </div>

              <h2>{kpi.value}</h2>
              <span>{kpi.description}</span>
            </div>
          ))}
        </section>

        <div className="welcome-panel">
          <h3>
            {analytics ? 'Analysis Complete!' : 'Welcome to InsightFlow'}
          </h3>
          <p>
            {analytics
              ? 'Your dataset has been processed and the key metrics are displayed above.'
              : 'Upload a CSV or Excel dataset to view your business performance metrics.'}
          </p>
        </div>

        <footer>
          InsightFlow © 2026 · Business Intelligence Platform
        </footer>
      </main>
    </div>
  )
}

export default App
