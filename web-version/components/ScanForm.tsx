'use client'

import { useState } from 'react'
import { Search, Globe } from 'lucide-react'

interface ScanFormProps {
  onScan: (url: string) => void
  isScanning: boolean
}

export default function ScanForm({ onScan, isScanning }: ScanFormProps) {
  const [url, setUrl] = useState('')

  const handleSubmit = (e: React.FormEvent) => {
    e.preventDefault()
    
    if (!url.trim()) {
      alert('Silakan masukkan URL yang valid')
      return
    }

    // Validasi URL sederhana
    if (!url.startsWith('http://') && !url.startsWith('https://')) {
      alert('URL harus dimulai dengan http:// atau https://')
      return
    }

    onScan(url)
  }

  const exampleUrls = [
    'http://testphp.vulnweb.com',
    'http://demo.testfire.net',
    'http://zero.webappsecurity.com'
  ]

  return (
    <div className="card">
      <form onSubmit={handleSubmit} className="space-y-6">
        <div>
          <label htmlFor="url" className="block text-sm font-semibold text-gray-700 mb-2">
            URL Target Website
          </label>
          <div className="relative">
            <Globe className="absolute left-3 top-1/2 transform -translate-y-1/2 text-gray-400 w-5 h-5" />
            <input
              type="text"
              id="url"
              value={url}
              onChange={(e) => setUrl(e.target.value)}
              placeholder="https://example.com"
              className="input-field pl-12"
              disabled={isScanning}
            />
          </div>
          <p className="mt-2 text-sm text-gray-500">
            Pastikan Anda memiliki izin untuk memindai website ini
          </p>
        </div>

        <button
          type="submit"
          disabled={isScanning}
          className="btn-primary w-full flex items-center justify-center space-x-2"
        >
          <Search className="w-5 h-5" />
          <span>{isScanning ? 'Memindai...' : 'Mulai Pemindaian'}</span>
        </button>

        <div className="pt-4 border-t border-gray-200">
          <p className="text-sm font-semibold text-gray-700 mb-3">Website Test (Legal untuk dipindai):</p>
          <div className="flex flex-wrap gap-2">
            {exampleUrls.map((exampleUrl) => (
              <button
                key={exampleUrl}
                type="button"
                onClick={() => setUrl(exampleUrl)}
                disabled={isScanning}
                className="text-sm px-3 py-1 bg-gray-100 hover:bg-gray-200 text-gray-700 rounded-full transition-colors duration-200 disabled:opacity-50"
              >
                {exampleUrl}
              </button>
            ))}
          </div>
        </div>
      </form>
    </div>
  )
}
