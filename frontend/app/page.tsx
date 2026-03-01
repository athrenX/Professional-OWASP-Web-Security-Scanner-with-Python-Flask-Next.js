'use client'

import { useState } from 'react'
import { Shield, Search, AlertTriangle, CheckCircle, XCircle, Download, Loader2, Globe, Lock, FileText } from 'lucide-react'
import ScanForm from '@/components/ScanForm'
import ScanResults from '@/components/ScanResults'
import FeatureCard from '@/components/FeatureCard'
import { ScannerAPI } from '@/lib/api'
import type { ScanResults as ScanResultsType } from '@/types/scan'

export default function Home() {
  const [isScanning, setIsScanning] = useState(false)
  const [scanResults, setScanResults] = useState<ScanResultsType | null>(null)

  const handleScan = async (url: string) => {
    setIsScanning(true)
    setScanResults(null)

    try {
      // Panggil API Backend Python menggunakan ScannerAPI client
      const response = await ScannerAPI.scanWebsite(url)

      if (response.status === 'error') {
        alert(response.error || 'Gagal melakukan pemindaian')
        return
      }

      if (response.data) {
        setScanResults(response.data)
      }
    } catch (error) {
      console.error('Error scanning:', error)
      alert('Terjadi kesalahan saat memindai. Pastikan API backend berjalan di http://localhost:5000')
    } finally {
      setIsScanning(false)
    }
  }

  return (
    <main className="min-h-screen">
      {/* Header */}
      <header className="bg-gradient-to-r from-primary to-secondary text-white py-6 shadow-lg">
        <div className="container mx-auto px-4">
          <div className="flex items-center justify-between">
            <div className="flex items-center space-x-3">
              <Shield className="w-10 h-10" />
              <div>
                <h1 className="text-2xl font-bold">OWASP Web Scanner</h1>
                <p className="text-sm opacity-90">Pemindai Keamanan Web Otomatis</p>
              </div>
            </div>
            <div className="hidden md:flex items-center space-x-2">
              <Lock className="w-5 h-5" />
              <span className="text-sm">v1.0.0</span>
            </div>
          </div>
        </div>
      </header>

      {/* Hero Section */}
      <section className="py-16">
        <div className="container mx-auto px-4">
          <div className="text-center mb-12">
            <h2 className="text-4xl md:text-5xl font-bold text-gray-800 mb-4">
              Lindungi Website Anda
            </h2>
            <p className="text-xl text-gray-600 max-w-2xl mx-auto">
              Deteksi kerentanan keamanan berdasarkan OWASP Top 10 dengan mudah dan cepat
            </p>
          </div>

          {/* Scan Form */}
          <div className="max-w-3xl mx-auto mb-16">
            <ScanForm onScan={handleScan} isScanning={isScanning} />
          </div>

          {/* Scanning Animation */}
          {isScanning && (
            <div className="max-w-3xl mx-auto card text-center py-12">
              <Loader2 className="w-16 h-16 mx-auto text-primary animate-spin mb-4" />
              <h3 className="text-2xl font-bold text-gray-800 mb-2">Memindai Keamanan...</h3>
              <p className="text-gray-600">Mohon tunggu, sedang menganalisis target website</p>
              <div className="mt-6 space-y-2 text-left max-w-md mx-auto">
                <div className="flex items-center space-x-2 text-sm text-gray-600">
                  <CheckCircle className="w-5 h-5 text-green-500" />
                  <span>Memeriksa header keamanan...</span>
                </div>
                <div className="flex items-center space-x-2 text-sm text-gray-600">
                  <Loader2 className="w-5 h-5 text-primary animate-spin" />
                  <span>Menguji injeksi SQL...</span>
                </div>
                <div className="flex items-center space-x-2 text-sm text-gray-400">
                  <div className="w-5 h-5" />
                  <span>Menguji kerentanan XSS...</span>
                </div>
              </div>
            </div>
          )}

          {/* Scan Results */}
          {scanResults && !isScanning && (
            <ScanResults results={scanResults} />
          )}
        </div>
      </section>

      {/* Features Section */}
      {!scanResults && !isScanning && (
        <section className="py-16 bg-white">
          <div className="container mx-auto px-4">
            <h2 className="text-3xl font-bold text-center text-gray-800 mb-12">
              Fitur Pemindaian
            </h2>
            <div className="grid grid-cols-1 md:grid-cols-3 gap-8">
              <FeatureCard
                icon={<Shield className="w-8 h-8" />}
                title="Analisis Header Keamanan"
                description="Deteksi header keamanan yang hilang atau tidak dikonfigurasi dengan benar"
                color="text-blue-600"
              />
              <FeatureCard
                icon={<AlertTriangle className="w-8 h-8" />}
                title="Deteksi SQL Injection"
                description="Identifikasi kerentanan injeksi SQL dengan berbagai payload"
                color="text-red-600"
              />
              <FeatureCard
                icon={<XCircle className="w-8 h-8" />}
                title="Deteksi XSS"
                description="Temukan kerentanan Cross-Site Scripting (XSS) pada aplikasi web"
                color="text-yellow-600"
              />
              <FeatureCard
                icon={<FileText className="w-8 h-8" />}
                title="Laporan Lengkap"
                description="Dapatkan laporan detail dengan rekomendasi perbaikan"
                color="text-green-600"
              />
              <FeatureCard
                icon={<Globe className="w-8 h-8" />}
                title="Akses Web"
                description="Gunakan di mana saja tanpa instalasi software"
                color="text-purple-600"
              />
              <FeatureCard
                icon={<Lock className="w-8 h-8" />}
                title="Standar OWASP"
                description="Berdasarkan panduan keamanan OWASP Top 10"
                color="text-indigo-600"
              />
            </div>
          </div>
        </section>
      )}

      {/* Disclaimer */}
      <section className="py-12 bg-yellow-50 border-t border-yellow-200">
        <div className="container mx-auto px-4">
          <div className="max-w-4xl mx-auto">
            <div className="flex items-start space-x-4">
              <AlertTriangle className="w-8 h-8 text-yellow-600 flex-shrink-0 mt-1" />
              <div>
                <h3 className="text-xl font-bold text-yellow-800 mb-2">⚠️ Penyangkalan Penting</h3>
                <p className="text-yellow-700 leading-relaxed">
                  Alat ini disediakan <strong>HANYA untuk tujuan pendidikan dan pengujian resmi</strong>. 
                  Anda HARUS mendapatkan izin tertulis eksplisit sebelum memindai sistem apa pun. 
                  Pemindaian tanpa otorisasi adalah <strong>ILEGAL</strong> dan dapat mengakibatkan tuntutan pidana. 
                  Pengembang tidak bertanggung jawab atas penyalahgunaan alat ini.
                </p>
              </div>
            </div>
          </div>
        </div>
      </section>

      {/* Footer */}
      <footer className="bg-gray-800 text-white py-8">
        <div className="container mx-auto px-4 text-center">
          <p className="mb-2">© 2026 OWASP Web Scanner - Pemindai Keamanan Web Otomatis</p>
          <p className="text-sm text-gray-400">Dibuat untuk tujuan pendidikan dan pengujian keamanan resmi</p>
        </div>
      </footer>
    </main>
  )
}
