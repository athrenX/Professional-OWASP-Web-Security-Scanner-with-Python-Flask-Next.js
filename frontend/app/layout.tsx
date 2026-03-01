import type { Metadata } from 'next'
import { Inter } from 'next/font/google'
import './globals.css'

const inter = Inter({ subsets: ['latin'] })

export const metadata: Metadata = {
  title: 'OWASP Web Scanner - Pemindai Keamanan Web',
  description: 'Pemindai Keamanan Web Otomatis berbasis OWASP Top 10',
  keywords: 'OWASP, Web Security, Scanner, Cybersecurity, Vulnerability',
}

export default function RootLayout({
  children,
}: {
  children: React.ReactNode
}) {
  return (
    <html lang="id">
      <body className={inter.className}>{children}</body>
    </html>
  )
}
