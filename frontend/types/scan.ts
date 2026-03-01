/**
 * TypeScript Types untuk Scan Results
 */
export interface ScanVulnerability {
  type: string
  severity: 'Tinggi' | 'Medium' | 'Rendah'
  description: string
  recommendation: string
  payload?: string
  url?: string
  header?: string
  error_pattern?: string
}

export interface SecurityHeader {
  present: boolean
  value: string | null
  description: string
}

export interface ScanSummary {
  total_vulnerabilities: number
  high_severity: number
  medium_severity: number
  scan_status: string
  target_url: string
}

export interface ScanResults {
  target: string
  scan_time: string
  security_headers: Record<string, SecurityHeader>
  sql_injection: ScanVulnerability[]
  xss: ScanVulnerability[]
  summary: ScanSummary
}

export interface ApiResponse {
  status: 'success' | 'error'
  data?: ScanResults
  error?: string
}
