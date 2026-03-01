"""
HTML Report Generator - Clean & Optimized
"""
from datetime import datetime
from typing import Dict, Any
import os

def get_severity_color(severity: str) -> str:
    """
    Get color code based on severity
    
    Args:
        severity: Severity level
        
    Returns:
        Color hex code
    """
    colors = {
        'Tinggi': '#dc3545',
        'Medium': '#ffc107',
        'Rendah': '#17a2b8'
    }
    return colors.get(severity, '#6c757d')

def generate_html_report(scan_results: Dict[str, Any]) -> str:
    """
    Generate professional HTML security report
    
    Args:
        scan_results: Dictionary containing scan results
        
    Returns:
        Path to generated HTML file
    """
    target = scan_results['target']
    scan_time = scan_results['scan_time']
    summary = scan_results['summary']
    
    html_content = f"""<!DOCTYPE html>
<html lang="id">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Laporan Keamanan - {target}</title>
    <style>
        * {{ margin: 0; padding: 0; box-sizing: border-box; }}
        body {{
            font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            padding: 20px;
            color: #333;
        }}
        .container {{
            max-width: 1200px;
            margin: 0 auto;
            background: white;
            border-radius: 12px;
            box-shadow: 0 20px 60px rgba(0,0,0,0.3);
            overflow: hidden;
        }}
        .header {{
            background: linear-gradient(135deg, #1e3c72 0%, #2a5298 100%);
            color: white;
            padding: 40px;
            text-align: center;
        }}
        .header h1 {{ font-size: 2.5em; margin-bottom: 10px; }}
        .header p {{ opacity: 0.9; font-size: 1.1em; }}
        .summary {{
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
            gap: 20px;
            padding: 30px;
            background: #f8f9fa;
        }}
        .stat-card {{
            background: white;
            padding: 25px;
            border-radius: 10px;
            box-shadow: 0 2px 10px rgba(0,0,0,0.1);
            text-align: center;
        }}
        .stat-card .number {{
            font-size: 3em;
            font-weight: bold;
            margin: 10px 0;
        }}
        .stat-card .label {{ color: #666; font-size: 0.9em; }}
        .section {{
            padding: 30px;
            border-bottom: 1px solid #e0e0e0;
        }}
        .section h2 {{
            color: #1e3c72;
            margin-bottom: 20px;
            padding-bottom: 10px;
            border-bottom: 3px solid #667eea;
        }}
        .vuln-card {{
            background: #fff;
            border-left: 4px solid #dc3545;
            padding: 20px;
            margin-bottom: 15px;
            border-radius: 5px;
            box-shadow: 0 2px 5px rgba(0,0,0,0.05);
        }}
        .vuln-card.medium {{ border-left-color: #ffc107; }}
        .vuln-header {{
            display: flex;
            justify-content: space-between;
            align-items: center;
            margin-bottom: 10px;
        }}
        .severity-badge {{
            padding: 5px 15px;
            border-radius: 20px;
            color: white;
            font-weight: bold;
            font-size: 0.85em;
        }}
        .high {{ background-color: #dc3545; }}
        .medium {{ background-color: #ffc107; color: #333; }}
        .low {{ background-color: #28a745; }}
        .vuln-details {{ color: #666; line-height: 1.6; }}
        .recommendation {{
            background: #e7f3ff;
            padding: 15px;
            border-radius: 5px;
            margin-top: 10px;
            border-left: 3px solid #2196F3;
        }}
        .footer {{
            text-align: center;
            padding: 30px;
            background: #f8f9fa;
            color: #666;
        }}
        @media print {{
            body {{ background: white; padding: 0; }}
            .container {{ box-shadow: none; }}
        }}
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>🔒 Laporan Pemindaian Keamanan</h1>
            <p>Target: {target}</p>
            <p>Waktu Scan: {scan_time}</p>
        </div>
        
        <div class="summary">
            <div class="stat-card">
                <div class="label">Total Kerentanan</div>
                <div class="number" style="color: #dc3545;">{summary.get('total_vulnerabilities', 0)}</div>
            </div>
            <div class="stat-card">
                <div class="label">Tingkat Tinggi</div>
                <div class="number" style="color: #dc3545;">{summary.get('high_severity', 0)}</div>
            </div>
            <div class="stat-card">
                <div class="label">Tingkat Medium</div>
                <div class="number" style="color: #ffc107;">{summary.get('medium_severity', 0)}</div>
            </div>
            <div class="stat-card">
                <div class="label">Status</div>
                <div class="number" style="color: #28a745; font-size: 1.5em;">✓</div>
                <div class="label">{summary.get('scan_status', 'Selesai')}</div>
            </div>
        </div>
        
        <div class="section">
            <h2>🛡️ Header Keamanan</h2>
"""
    
    # Security Headers
    for header, data in scan_results['security_headers'].items():
        status = "✓ Ada" if data['present'] else "✗ Tidak Ada"
        color = "#28a745" if data['present'] else "#dc3545"
        html_content += f"""
            <div class="vuln-card {'medium' if not data['present'] else ''}" style="border-left-color: {color};">
                <div class="vuln-header">
                    <strong>{header}</strong>
                    <span class="severity-badge {'high' if not data['present'] else 'low'}">{status}</span>
                </div>
                <div class="vuln-details">
                    <p>{data['description']}</p>
                    {f'<p><strong>Nilai:</strong> {data["value"]}</p>' if data['present'] else ''}
                </div>
            </div>
"""
    
    # SQL Injection Vulnerabilities
    if scan_results['sql_injection']:
        html_content += """
        </div>
        <div class="section">
            <h2>⚠️ Kerentanan SQL Injection</h2>
"""
        for vuln in scan_results['sql_injection']:
            html_content += f"""
            <div class="vuln-card">
                <div class="vuln-header">
                    <strong>{vuln['type']}</strong>
                    <span class="severity-badge high">{vuln['severity']}</span>
                </div>
                <div class="vuln-details">
                    <p>{vuln['description']}</p>
                    <p><strong>Payload:</strong> <code>{vuln['payload']}</code></p>
                    <p><strong>Pola Error:</strong> {vuln['error_pattern']}</p>
                </div>
                <div class="recommendation">
                    <strong>💡 Rekomendasi:</strong> {vuln['recommendation']}
                </div>
            </div>
"""
    
    # XSS Vulnerabilities
    if scan_results['xss']:
        html_content += """
        </div>
        <div class="section">
            <h2>⚠️ Kerentanan Cross-Site Scripting (XSS)</h2>
"""
        for vuln in scan_results['xss']:
            html_content += f"""
            <div class="vuln-card">
                <div class="vuln-header">
                    <strong>{vuln['type']}</strong>
                    <span class="severity-badge high">{vuln['severity']}</span>
                </div>
                <div class="vuln-details">
                    <p>{vuln['description']}</p>
                    <p><strong>Payload:</strong> <code>{vuln['payload']}</code></p>
                </div>
                <div class="recommendation">
                    <strong>💡 Rekomendasi:</strong> {vuln['recommendation']}
                </div>
            </div>
"""
    
    html_content += """
        </div>
        <div class="footer">
            <p><strong>OWASP Web Security Scanner v2.0</strong></p>
            <p>Dibuat untuk pendidikan cybersecurity</p>
            <p style="margin-top: 10px; font-size: 0.9em;">
                ⚠️ Disclaimer: Gunakan tool ini hanya pada sistem yang Anda miliki atau memiliki izin eksplisit untuk menguji.
            </p>
        </div>
    </div>
</body>
</html>
"""
    
    # Save report
    timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
    filename = f'laporan_keamanan_{timestamp}.html'
    
    with open(filename, 'w', encoding='utf-8') as f:
        f.write(html_content)
    
    return os.path.abspath(filename)
