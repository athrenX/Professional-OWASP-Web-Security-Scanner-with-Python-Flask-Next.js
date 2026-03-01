'use client'

import { Shield, AlertTriangle, CheckCircle, XCircle, Download, ExternalLink, FileJson, FileText } from 'lucide-react'
import { useState } from 'react'

interface ScanResultsProps {
  results: any
}

export default function ScanResults({ results }: ScanResultsProps) {
  // Safe destructuring with defaults
  const target = results?.target || 'N/A'
  const scan_time = results?.scan_time || 'N/A'
  const summary = results?.summary || { total_vulnerabilities: 0, high: 0, medium: 0, low: 0 }
  const security_headers = results?.security_headers || {}
  const sql_injection = results?.sql_injection || []
  const xss = results?.xss || []
  
  const [downloading, setDownloading] = useState(false)

  const downloadReport = async (format: 'json' | 'pdf') => {
    try {
      setDownloading(true)
      
      if (format === 'pdf') {
        // Generate PDF using browser print
        generatePDFReport()
        setDownloading(false)
        return
      }
      
      // JSON download
      const response = await fetch(`http://localhost:5000/api/download/${format}`, {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({ results })
      })

      if (!response.ok) {
        throw new Error('Download failed')
      }

      // Get filename from response headers or create default
      const contentDisposition = response.headers.get('Content-Disposition')
      let filename = `security_report_${Date.now()}.${format}`
      
      if (contentDisposition) {
        const matches = /filename[^;=\n]*=((['"]).*?\2|[^;\n]*)/.exec(contentDisposition)
        if (matches != null && matches[1]) {
          filename = matches[1].replace(/['"]/g, '')
        }
      }

      // Download file
      const blob = await response.blob()
      const url = window.URL.createObjectURL(blob)
      const a = document.createElement('a')
      a.href = url
      a.download = filename
      document.body.appendChild(a)
      a.click()
      window.URL.revokeObjectURL(url)
      document.body.removeChild(a)
      
      alert(`✅ Report downloaded successfully as ${format.toUpperCase()}!`)
    } catch (error) {
      console.error('Download error:', error)
      alert('❌ Failed to download report. Please try again.')
    } finally {
      setDownloading(false)
    }
  }

  const generatePDFReport = () => {
    // Create printable HTML content
    const printWindow = window.open('', '_blank')
    if (!printWindow) {
      alert('❌ Please allow pop-ups to generate PDF')
      return
    }

    const htmlContent = `
<!DOCTYPE html>
<html>
<head>
    <meta charset="UTF-8">
    <title>OWASP Security Report - ${target}</title>
    <style>
        @page { margin: 2cm; }
        body { font-family: Arial, sans-serif; line-height: 1.6; color: #333; }
        .header { text-align: center; border-bottom: 3px solid #667eea; padding-bottom: 20px; margin-bottom: 30px; }
        h1 { color: #667eea; margin: 0; }
        .info-box { background: #f8f9fa; border-left: 4px solid #667eea; padding: 15px; margin: 20px 0; }
        .summary { display: grid; grid-template-columns: repeat(4, 1fr); gap: 15px; margin: 30px 0; }
        .card { background: linear-gradient(135deg, #667eea, #764ba2); color: white; padding: 20px; border-radius: 8px; text-align: center; }
        .card.high { background: linear-gradient(135deg, #f093fb, #f5576c); }
        .card.medium { background: linear-gradient(135deg, #ffd89b, #ff6b6b); }
        .card.low { background: linear-gradient(135deg, #84fab0, #8fd3f4); }
        .card h2 { margin: 0; font-size: 2.5em; }
        .card p { margin: 10px 0 0; }
        table { width: 100%; border-collapse: collapse; margin: 20px 0; }
        th, td { padding: 12px; text-align: left; border-bottom: 1px solid #ddd; }
        th { background: #667eea; color: white; }
        .severity-high { color: #f5576c; font-weight: bold; }
        .severity-medium { color: #ff6b6b; font-weight: bold; }
        .severity-low { color: #8fd3f4; font-weight: bold; }
        .section { margin: 40px 0; page-break-inside: avoid; }
        .section h2 { color: #667eea; border-bottom: 2px solid #667eea; padding-bottom: 10px; }
        .badge { display: inline-block; padding: 4px 12px; border-radius: 12px; font-size: 0.85em; font-weight: 600; }
        .badge-present { background: #84fab0; color: #155724; }
        .badge-missing { background: #f5576c; color: white; }
        @media print { body { margin: 0; } }
    </style>
</head>
<body>
    <div class="header">
        <h1>🔒 OWASP Security Scan Report</h1>
        <p>Automated Web Application Security Assessment</p>
    </div>
    
    <div class="info-box">
        <p><strong>Target URL:</strong> ${target}</p>
        <p><strong>Scan Time:</strong> ${scan_time}</p>
        <p><strong>Generated:</strong> ${new Date().toISOString().replace('T', ' ').substr(0, 19)} UTC</p>
    </div>
    
    <div class="section">
        <h2>📊 Vulnerability Summary</h2>
        <div class="summary">
            <div class="card">
                <h2>${summary.total_vulnerabilities}</h2>
                <p>Total Issues</p>
            </div>
            <div class="card high">
                <h2>${summary.high}</h2>
                <p>High Severity</p>
            </div>
            <div class="card medium">
                <h2>${summary.medium}</h2>
                <p>Medium Severity</p>
            </div>
            <div class="card low">
                <h2>${summary.low}</h2>
                <p>Low Severity</p>
            </div>
        </div>
    </div>
    
    <div class="section">
        <h2>🛡️ Security Headers</h2>
        <table>
            <tr><th>Header</th><th>Status</th><th>Description</th></tr>
            ${Object.entries(security_headers).map(([header, details]: [string, any]) => `
                <tr>
                    <td><strong>${header}</strong></td>
                    <td><span class="badge ${details.present ? 'badge-present' : 'badge-missing'}">${details.present ? '✓ Present' : '✗ Missing'}</span></td>
                    <td>${details.description || 'Security header'}</td>
                </tr>
            `).join('')}
        </table>
    </div>
    
    <div class="section">
        <h2>🔍 SQL Injection Vulnerabilities</h2>
        ${sql_injection.length > 0 ? `
            <p>Found <strong class="severity-high">${sql_injection.length}</strong> potential vulnerabilities:</p>
            <table>
                <tr><th>Type</th><th>Severity</th><th>Parameter</th></tr>
                ${sql_injection.slice(0, 10).map((v: any) => `
                    <tr>
                        <td>${v.type || 'SQL Injection'}</td>
                        <td><span class="severity-${v.severity?.toLowerCase() || 'high'}">${v.severity || 'High'}</span></td>
                        <td>${v.parameter || 'N/A'}</td>
                    </tr>
                `).join('')}
            </table>
        ` : '<p style="color: green;">✅ No SQL injection vulnerabilities detected.</p>'}
    </div>
    
    <div class="section">
        <h2>⚠️ Cross-Site Scripting (XSS)</h2>
        ${xss.length > 0 ? `
            <p>Found <strong class="severity-medium">${xss.length}</strong> potential vulnerabilities:</p>
            <table>
                <tr><th>Type</th><th>Severity</th><th>Parameter</th></tr>
                ${xss.slice(0, 10).map((v: any) => `
                    <tr>
                        <td>${v.type || 'XSS'}</td>
                        <td><span class="severity-${v.severity?.toLowerCase() || 'medium'}">${v.severity || 'Medium'}</span></td>
                        <td>${v.parameter || 'N/A'}</td>
                    </tr>
                `).join('')}
            </table>
        ` : '<p style="color: green;">✅ No XSS vulnerabilities detected.</p>'}
    </div>
    
    <div class="section">
        <h2>💡 Recommendations</h2>
        <ul>
            <li><strong>SQL Injection:</strong> Use parameterized queries</li>
            <li><strong>XSS:</strong> Implement input validation and output encoding</li>
            <li><strong>Security Headers:</strong> Configure all recommended headers</li>
            <li><strong>HTTPS:</strong> Always use HTTPS with HSTS</li>
        </ul>
    </div>
    
    <div style="margin-top: 50px; padding-top: 20px; border-top: 2px solid #ddd; text-align: center; color: #666; font-size: 0.9em;">
        <p><strong>OWASP Security Scanner v2.0</strong></p>
        <p>Always obtain proper authorization before scanning.</p>
    </div>
</body>
</html>
    `

    printWindow.document.write(htmlContent)
    printWindow.document.close()
    
    // Auto print after load
    setTimeout(() => {
      printWindow.print()
    }, 500)
  }

  return (
    <div className="max-w-6xl mx-auto space-y-6">
      {/* Summary Cards */}
      <div className="grid grid-cols-1 md:grid-cols-4 gap-6">
        <div className="card text-center border-t-4 border-purple-500">
          <div className="text-4xl font-bold text-gray-800 mb-2">{summary.total_vulnerabilities}</div>
          <div className="text-sm text-gray-600">Total Kerentanan</div>
        </div>
        <div className="card text-center border-t-4 border-red-500">
          <div className="text-4xl font-bold text-red-600 mb-2">{summary.high}</div>
          <div className="text-sm text-gray-600">Tingkat Tinggi</div>
        </div>
        <div className="card text-center border-t-4 border-yellow-500">
          <div className="text-4xl font-bold text-yellow-600 mb-2">{summary.medium}</div>
          <div className="text-sm text-gray-600">Tingkat Menengah</div>
        </div>
        <div className="card text-center border-t-4 border-blue-500">
          <div className="text-4xl font-bold text-blue-600 mb-2">{summary.low}</div>
          <div className="text-sm text-gray-600">Tingkat Rendah</div>
        </div>
      </div>

      {/* Scan Info */}
      <div className="card">
        <div className="flex items-center justify-between mb-4">
          <h2 className="text-2xl font-bold text-gray-800 flex items-center space-x-2">
            <Shield className="w-6 h-6 text-primary" />
            <span>Informasi Pemindaian</span>
          </h2>
          <div className="flex space-x-2">
            <button 
              onClick={() => downloadReport('json')} 
              disabled={downloading}
              className="btn-secondary text-sm flex items-center space-x-2 hover:bg-blue-600 hover:text-white transition-colors"
            >
              <FileJson className="w-4 h-4" />
              <span>{downloading ? 'Downloading...' : 'JSON'}</span>
            </button>
            <button 
              onClick={() => downloadReport('pdf')} 
              disabled={downloading}
              className="btn-primary text-sm flex items-center space-x-2"
            >
              <FileText className="w-4 h-4" />
              <span>{downloading ? 'Downloading...' : 'PDF'}</span>
            </button>
          </div>
        </div>
        <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
          <div>
            <p className="text-sm text-gray-600 mb-1">URL Target:</p>
            <p className="font-semibold text-gray-800 flex items-center space-x-2">
              <span className="truncate">{target}</span>
              <ExternalLink className="w-4 h-4 text-gray-400 flex-shrink-0" />
            </p>
          </div>
          <div>
            <p className="text-sm text-gray-600 mb-1">Waktu Pemindaian:</p>
            <p className="font-semibold text-gray-800">{scan_time}</p>
          </div>
        </div>
      </div>

      {/* Security Headers */}
      <div className="card">
        <h2 className="text-2xl font-bold text-gray-800 mb-6 flex items-center space-x-2">
          <Shield className="w-6 h-6 text-blue-600" />
          <span>Analisis Header Keamanan</span>
        </h2>
        <div className="overflow-x-auto">
          <table className="w-full">
            <thead>
              <tr className="bg-gray-50">
                <th className="px-4 py-3 text-left text-sm font-semibold text-gray-700">Header</th>
                <th className="px-4 py-3 text-center text-sm font-semibold text-gray-700">Status</th>
                <th className="px-4 py-3 text-left text-sm font-semibold text-gray-700">Deskripsi</th>
              </tr>
            </thead>
            <tbody className="divide-y divide-gray-200">
              {Object.entries(security_headers).map(([header, details]: [string, any]) => (
                <tr key={header} className="hover:bg-gray-50 transition-colors">
                  <td className="px-4 py-3">
                    <code className="text-sm bg-gray-100 px-2 py-1 rounded">{header}</code>
                  </td>
                  <td className="px-4 py-3 text-center">
                    {details.present ? (
                      <span className="inline-flex items-center space-x-1 text-green-600">
                        <CheckCircle className="w-5 h-5" />
                        <span className="text-sm font-semibold">Ada</span>
                      </span>
                    ) : (
                      <span className="inline-flex items-center space-x-1 text-red-600">
                        <XCircle className="w-5 h-5" />
                        <span className="text-sm font-semibold">Tidak Ada</span>
                      </span>
                    )}
                  </td>
                  <td className="px-4 py-3 text-sm text-gray-600">{details.description}</td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      </div>

      {/* SQL Injection Results */}
      <div className="card">
        <h2 className="text-2xl font-bold text-gray-800 mb-4 flex items-center space-x-2">
          <AlertTriangle className="w-6 h-6 text-red-600" />
          <span>Injeksi SQL</span>
        </h2>
        {sql_injection.length > 0 ? (
          <div className="space-y-4">
            {sql_injection.map((vuln: any, idx: number) => (
              <div key={idx} className="p-4 bg-red-50 border-l-4 border-red-500 rounded">
                <div className="flex items-center justify-between mb-2">
                  <span className="font-semibold text-red-800">{vuln.type}</span>
                  <span className="badge badge-high">{vuln.severity}</span>
                </div>
                <p className="text-sm text-gray-700 mb-2">{vuln.description}</p>
                <div className="text-xs bg-white p-2 rounded">
                  <span className="text-gray-600">Payload:</span> <code>{vuln.payload}</code>
                </div>
              </div>
            ))}
          </div>
        ) : (
          <div className="flex items-center space-x-2 text-green-600 bg-green-50 p-4 rounded">
            <CheckCircle className="w-5 h-5" />
            <span className="font-semibold">Tidak ada kerentanan injeksi SQL terdeteksi</span>
          </div>
        )}
      </div>

      {/* XSS Results */}
      <div className="card">
        <h2 className="text-2xl font-bold text-gray-800 mb-4 flex items-center space-x-2">
          <AlertTriangle className="w-6 h-6 text-yellow-600" />
          <span>Cross-Site Scripting (XSS)</span>
        </h2>
        {xss.length > 0 ? (
          <div className="space-y-4">
            {xss.map((vuln: any, idx: number) => (
              <div key={idx} className="p-4 bg-yellow-50 border-l-4 border-yellow-500 rounded">
                <div className="flex items-center justify-between mb-2">
                  <span className="font-semibold text-yellow-800">{vuln.type}</span>
                  <span className="badge badge-high">{vuln.severity}</span>
                </div>
                <p className="text-sm text-gray-700 mb-2">{vuln.description}</p>
                <div className="text-xs bg-white p-2 rounded">
                  <span className="text-gray-600">Payload:</span> <code>{vuln.payload}</code>
                </div>
              </div>
            ))}
          </div>
        ) : (
          <div className="flex items-center space-x-2 text-green-600 bg-green-50 p-4 rounded">
            <CheckCircle className="w-5 h-5" />
            <span className="font-semibold">Tidak ada kerentanan XSS terdeteksi</span>
          </div>
        )}
      </div>

      {/* Recommendations */}
      {summary.total_vulnerabilities > 0 && (
        <div className="card bg-blue-50 border-l-4 border-blue-500">
          <h3 className="text-xl font-bold text-blue-800 mb-4">💡 Rekomendasi Keamanan</h3>
          <ul className="space-y-2 text-sm text-gray-700">
            <li className="flex items-start space-x-2">
              <span className="text-blue-600 font-bold">•</span>
              <span>Implementasikan semua header keamanan yang hilang di konfigurasi server Anda</span>
            </li>
            <li className="flex items-start space-x-2">
              <span className="text-blue-600 font-bold">•</span>
              <span>Gunakan parameterized queries untuk mencegah injeksi SQL</span>
            </li>
            <li className="flex items-start space-x-2">
              <span className="text-blue-600 font-bold">•</span>
              <span>Terapkan sanitasi input dan output encoding untuk mencegah XSS</span>
            </li>
            <li className="flex items-start space-x-2">
              <span className="text-blue-600 font-bold">•</span>
              <span>Lakukan penetration testing secara berkala</span>
            </li>
          </ul>
        </div>
      )}
    </div>
  )
}
