'use client'

import { Shield, AlertTriangle, CheckCircle, XCircle, Download, ExternalLink } from 'lucide-react'

interface ScanResultsProps {
  results: any
}

export default function ScanResults({ results }: ScanResultsProps) {
  const { target, scan_time, summary, security_headers, sql_injection, xss } = results

  const downloadReport = () => {
    alert('Fitur download laporan akan segera tersedia!')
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
          <button onClick={downloadReport} className="btn-secondary text-sm flex items-center space-x-2">
            <Download className="w-4 h-4" />
            <span>Download Laporan</span>
          </button>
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
