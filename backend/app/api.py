"""
Flask API Routes - Clean & Type-Safe Implementation
RESTful API for OWASP security scanner
"""
from flask import Flask, request, jsonify, send_file
from flask_cors import CORS
from typing import Dict, Any, Tuple
import sys
import os
import json
from datetime import datetime
from io import BytesIO

# Add parent directory to path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from core.scanner import WebSecurityScanner
from core.validators import validate_url, is_safe_url
from core.exceptions import InvalidURLError, UnsafeURLError, ScanError
from app.config import CORS_ORIGINS
from app.docs import get_api_docs
from utils.logger import get_logger

app = Flask(__name__)
CORS(app, origins=CORS_ORIGINS)

# Logger instance
logger = get_logger(__name__)


@app.route('/')
def index() -> str:
    """Root endpoint with API info"""
    return """
    <h1>OWASP Security Scanner API v2.0</h1>
    <p>RESTful API for automated web security scanning</p>
    <h2>Endpoints:</h2>
    <ul>
        <li><code>GET /api/health</code> - Health check</li>
        <li><code>POST /api/scan</code> - Perform security scan</li>
        <li><code>GET /api/docs</code> - API documentation</li>
    </ul>
    <p><a href="/api/docs">View API Documentation</a></p>
    """


@app.route('/api/docs', methods=['GET'])
def api_documentation() -> Tuple[Dict[str, Any], int]:
    """
    API documentation endpoint (OpenAPI/Swagger)
    
    Returns:
        OpenAPI specification in JSON format
    """
    return jsonify(get_api_docs()), 200


@app.errorhandler(404)
def not_found(error: Any) -> Tuple[Dict[str, str], int]:
    """Handle 404 errors"""
    return jsonify({
        'error': 'Endpoint tidak ditemukan',
        'status': 'error'
    }), 404


@app.errorhandler(500)
def internal_error(error: Any) -> Tuple[Dict[str, str], int]:
    """Handle 500 errors"""
    logger.error(f"Internal server error: {str(error)}")
    return jsonify({
        'error': 'Internal server error',
        'status': 'error'
    }), 500

@app.route('/api/health', methods=['GET'])
def health_check() -> Tuple[Dict[str, str], int]:
    """
    Health check endpoint
    
    Returns:
        JSON response with service status
        
    Example:
        GET /api/health
        >>> {"status": "healthy", "service": "OWASP Scanner API", "version": "2.0"}
    """
    return jsonify({
        'status': 'healthy',
        'service': 'OWASP Scanner API',
        'version': '2.0'
    }), 200


@app.route('/api/scan', methods=['POST'])
def scan_website() -> Tuple[Dict[str, Any], int]:
    """
    Main scanning endpoint
    
    Request Body:
        {
            "url": "http://example.com"
        }
        
    Returns:
        JSON response with scan results or error
        
    Example:
        POST /api/scan
        {"url": "http://testphp.vulnweb.com"}
        
    Status Codes:
        200: Scan completed successfully
        400: Invalid request (missing URL or invalid format)
        403: Unsafe URL (localhost/internal)
        500: Internal server error
    """
    try:
        # Validate request body
        data = request.get_json()
        
        if not data or 'url' not in data:
            logger.warning("Scan request missing URL")
            return jsonify({
                'error': 'URL diperlukan dalam request body',
                'status': 'error'
            }), 400
        
        target_url = data.get('url', '').strip()
        
        if not target_url:
            return jsonify({
                'error': 'URL tidak boleh kosong',
                'status': 'error'
            }), 400
        
        # Validate URL format
        is_valid, result = validate_url(target_url)
        
        if not is_valid:
            logger.warning(f"Invalid URL format: {target_url}")
            return jsonify({
                'error': result,
                'status': 'error'
            }), 400
        
        # Use validated URL
        target_url = result
        logger.info(f"Scan request received for: {target_url}")
        
        # Safety check (optional - uncomment for production)
        # if not is_safe_url(target_url):
        #     logger.warning(f"Unsafe URL blocked: {target_url}")
        #     return jsonify({
        #         'error': 'URL tidak aman untuk dipindai (localhost/internal)',
        #         'status': 'error'
        #     }), 403
        
        # Perform scan
        scanner = WebSecurityScanner(target_url)
        results = scanner.run_full_scan()
        
        logger.info(f"Scan completed for: {target_url}")
        
        return jsonify({
            'status': 'success',
            'data': results
        }), 200
        
    except InvalidURLError as e:
        logger.error(f"URL validation error: {str(e)}")
        return jsonify({
            'error': str(e),
            'status': 'error'
        }), 400
        
    except UnsafeURLError as e:
        logger.warning(f"Unsafe URL: {str(e)}")
        return jsonify({
            'error': str(e),
            'status': 'error'
        }), 403
        
    except ScanError as e:
        logger.error(f"Scan error: {str(e)}")
        return jsonify({
            'error': f'Kesalahan saat melakukan scan: {str(e)}',
            'status': 'error'
        }), 500
        
    except Exception as e:
        logger.error(f"Unexpected error: {str(e)}", exc_info=True)
        return jsonify({
            'error': f'Terjadi kesalahan: {str(e)}',
            'status': 'error'
        }), 500


@app.route('/api/download/json', methods=['POST'])
def download_json_report() -> Any:
    """
    Download scan results as JSON (International Format - OWASP Standard)
    
    Request Body:
        {
            "results": {...}  // Scan results object
        }
        
    Returns:
        JSON file download with OWASP standard format
        
    Example:
        POST /api/download/json
        {"results": {...}}
    """
    try:
        data = request.get_json()
        
        if not data or 'results' not in data:
            return jsonify({
                'error': 'Scan results required',
                'status': 'error'
            }), 400
        
        results = data['results']
        
        # Format sesuai OWASP standard
        owasp_report = {
            "report_metadata": {
                "version": "OWASP-2.0",
                "generated_at": datetime.utcnow().isoformat() + "Z",
                "scanner": "OWASP Web Security Scanner",
                "format": "application/json"
            },
            "scan_info": {
                "target_url": results.get('target', ''),
                "scan_timestamp": results.get('scan_time', ''),
                "scan_duration": "N/A"
            },
            "vulnerability_summary": {
                "total_vulnerabilities": results.get('summary', {}).get('total_vulnerabilities', 0),
                "severity_breakdown": {
                    "high": results.get('summary', {}).get('high', 0),
                    "medium": results.get('summary', {}).get('medium', 0),
                    "low": results.get('summary', {}).get('low', 0)
                }
            },
            "findings": {
                "security_headers": _format_headers_for_owasp(results.get('security_headers', {})),
                "sql_injection": results.get('sql_injection', []),
                "cross_site_scripting": results.get('xss', [])
            },
            "recommendations": _generate_recommendations(results)
        }
        
        # Create JSON file in memory
        json_data = json.dumps(owasp_report, indent=2, ensure_ascii=False)
        buffer = BytesIO(json_data.encode('utf-8'))
        buffer.seek(0)
        
        # Generate filename
        target = results.get('target', 'unknown')
        safe_target = ''.join(c if c.isalnum() else '_' for c in target)
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        filename = f"security_report_{safe_target}_{timestamp}.json"
        
        logger.info(f"JSON report generated: {filename}")
        
        return send_file(
            buffer,
            mimetype='application/json',
            as_attachment=True,
            download_name=filename
        )
        
    except Exception as e:
        logger.error(f"Error generating JSON report: {str(e)}")
        return jsonify({
            'error': f'Failed to generate report: {str(e)}',
            'status': 'error'
        }), 500


@app.route('/api/download/pdf', methods=['POST'])
def download_pdf_report() -> Any:
    """
    Download scan results as HTML (can be printed to PDF)
    
    Request Body:
        {
            "results": {...}  // Scan results object
        }
        
    Returns:
        HTML file download with professional OWASP format (print to PDF in browser)
    """
    try:
        data = request.get_json()
        
        if not data or 'results' not in data:
            return jsonify({
                'error': 'Scan results required',
                'status': 'error'
            }), 400
        
        results = data['results']
        
        # Generate HTML report
        html_content = _generate_html_report(results)
        
        # Generate filename
        target = results.get('target', 'unknown')
        safe_target = ''.join(c if c.isalnum() else '_' for c in target)
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        filename = f"security_report_{safe_target}_{timestamp}.html"
        
        logger.info(f"HTML report generated: {filename}")
        
        # Create buffer
        buffer = BytesIO(html_content.encode('utf-8'))
        buffer.seek(0)
        
        return send_file(
            buffer,
            mimetype='text/html',
            as_attachment=True,
            download_name=filename
        )
        
    except Exception as e:
        logger.error(f"Error generating report: {str(e)}")
        return jsonify({
            'error': f'Failed to generate report: {str(e)}',
            'status': 'error'
        }), 500


def _format_headers_for_owasp(headers: Dict[str, Any]) -> list:
    """Format security headers for OWASP standard"""
    formatted = []
    for header, details in headers.items():
        formatted.append({
            "header_name": header,
            "present": details.get('present', False),
            "severity": "high" if not details.get('present') else "info",
            "description": details.get('description', ''),
            "recommendation": details.get('recommendation', '')
        })
    return formatted


def _generate_recommendations(results: Dict[str, Any]) -> list:
    """Generate security recommendations based on findings"""
    recommendations = []
    
    # Check missing headers
    for header, details in results.get('security_headers', {}).items():
        if not details.get('present'):
            recommendations.append({
                "category": "Security Headers",
                "priority": "high",
                "title": f"Implement {header}",
                "description": details.get('recommendation', f"Add {header} to server configuration")
            })
    
    # SQL Injection recommendations
    if results.get('sql_injection'):
        recommendations.append({
            "category": "SQL Injection",
            "priority": "critical",
            "title": "Prevent SQL Injection",
            "description": "Use parameterized queries and prepared statements. Never concatenate user input directly into SQL queries."
        })
    
    # XSS recommendations
    if results.get('xss'):
        recommendations.append({
            "category": "Cross-Site Scripting",
            "priority": "high",
            "title": "Prevent XSS Attacks",
            "description": "Implement input validation and output encoding. Use Content Security Policy (CSP) headers."
        })
    
    return recommendations


def _generate_pdf_report(results: Dict[str, Any]) -> BytesIO:
    """Generate PDF report - Falls back to HTML if ReportLab not available"""
    try:
        from reportlab.lib.pagesizes import letter, A4
        from reportlab.lib import colors
        from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
        from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer, PageBreak
        from reportlab.lib.units import inch
        
        buffer = BytesIO()
        doc = SimpleDocTemplate(buffer, pagesize=A4)
        story = []
        styles = getSampleStyleSheet()
        
        # Title
        title_style = ParagraphStyle(
            'CustomTitle',
            parent=styles['Heading1'],
            fontSize=24,
            textColor=colors.HexColor('#1a1a1a'),
            spaceAfter=30
        )
        story.append(Paragraph("OWASP Security Scan Report", title_style))
        story.append(Spacer(1, 0.2*inch))
        
        # Scan Info
        story.append(Paragraph(f"<b>Target URL:</b> {results.get('target', 'N/A')}", styles['Normal']))
        story.append(Paragraph(f"<b>Scan Time:</b> {results.get('scan_time', 'N/A')}", styles['Normal']))
        story.append(Paragraph(f"<b>Generated:</b> {datetime.now().strftime('%Y-%m-%d %H:%M:%S UTC')}", styles['Normal']))
        story.append(Spacer(1, 0.3*inch))
        
        # Summary Table
        summary = results.get('summary', {})
        summary_data = [
            ['Vulnerability Summary', 'Count'],
            ['Total Vulnerabilities', str(summary.get('total_vulnerabilities', 0))],
            ['High Severity', str(summary.get('high', 0))],
            ['Medium Severity', str(summary.get('medium', 0))],
            ['Low Severity', str(summary.get('low', 0))]
        ]
        
        summary_table = Table(summary_data, colWidths=[3*inch, 1.5*inch])
        summary_table.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#667eea')),
            ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
            ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
            ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
            ('FONTSIZE', (0, 0), (-1, 0), 14),
            ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
            ('BACKGROUND', (0, 1), (-1, -1), colors.beige),
            ('GRID', (0, 0), (-1, -1), 1, colors.black)
        ]))
        
        story.append(summary_table)
        story.append(Spacer(1, 0.4*inch))
        
        # Findings
        story.append(Paragraph("<b>Security Findings</b>", styles['Heading2']))
        story.append(Spacer(1, 0.2*inch))
        
        # SQL Injection
        sql_vulns = results.get('sql_injection', [])
        if sql_vulns:
            story.append(Paragraph(f"<b>SQL Injection Vulnerabilities: {len(sql_vulns)}</b>", styles['Heading3']))
            for vuln in sql_vulns[:5]:  # Limit to 5
                story.append(Paragraph(f"• {vuln.get('type', 'SQL Injection')} - {vuln.get('severity', 'High')}", styles['Normal']))
        
        story.append(Spacer(1, 0.2*inch))
        
        # XSS
        xss_vulns = results.get('xss', [])
        if xss_vulns:
            story.append(Paragraph(f"<b>XSS Vulnerabilities: {len(xss_vulns)}</b>", styles['Heading3']))
            for vuln in xss_vulns[:5]:  # Limit to 5
                story.append(Paragraph(f"• {vuln.get('type', 'XSS')} - {vuln.get('severity', 'Medium')}", styles['Normal']))
        
        doc.build(story)
        buffer.seek(0)
        return buffer
        
    except ImportError:
        # Fallback: Simple text-based PDF
        logger.warning("ReportLab not installed, using fallback")
        return _generate_simple_pdf(results)


def _generate_html_report(results: Dict[str, Any]) -> str:
    """Generate professional HTML report (can be printed to PDF)"""
    
    summary = results.get('summary', {})
    target = results.get('target', 'N/A')
    scan_time = results.get('scan_time', 'N/A')
    sql_vulns = results.get('sql_injection', [])
    xss_vulns = results.get('xss', [])
    security_headers = results.get('security_headers', {})
    
    html = f"""
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>OWASP Security Scan Report</title>
    <style>
        @media print {{
            body {{ margin: 0; }}
            .no-print {{ display: none; }}
        }}
        body {{
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            line-height: 1.6;
            color: #333;
            max-width: 1200px;
            margin: 0 auto;
            padding: 20px;
            background: #f5f5f5;
        }}
        .container {{
            background: white;
            padding: 40px;
            box-shadow: 0 2px 10px rgba(0,0,0,0.1);
        }}
        .header {{
            text-align: center;
            border-bottom: 4px solid #667eea;
            padding-bottom: 20px;
            margin-bottom: 30px;
        }}
        h1 {{
            color: #667eea;
            margin: 0;
            font-size: 2.5em;
        }}
        .subtitle {{
            color: #666;
            font-size: 1.1em;
            margin-top: 10px;
        }}
        .info-box {{
            background: #f8f9fa;
            border-left: 4px solid #667eea;
            padding: 15px;
            margin: 20px 0;
        }}
        .info-box strong {{
            color: #667eea;
        }}
        .summary-grid {{
            display: grid;
            grid-template-columns: repeat(4, 1fr);
            gap: 20px;
            margin: 30px 0;
        }}
        .summary-card {{
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            padding: 20px;
            border-radius: 8px;
            text-align: center;
        }}
        .summary-card.high {{
            background: linear-gradient(135deg, #f093fb 0%, #f5576c 100%);
        }}
        .summary-card.medium {{
            background: linear-gradient(135deg, #ffd89b 0%, #ff6b6b 100%);
        }}
        .summary-card.low {{
            background: linear-gradient(135deg, #84fab0 0%, #8fd3f4 100%);
        }}
        .summary-card h3 {{
            margin: 0;
            font-size: 3em;
        }}
        .summary-card p {{
            margin: 10px 0 0 0;
            opacity: 0.9;
        }}
        table {{
            width: 100%;
            border-collapse: collapse;
            margin: 20px 0;
        }}
        th, td {{
            padding: 12px;
            text-align: left;
            border-bottom: 1px solid #ddd;
        }}
        th {{
            background: #667eea;
            color: white;
            font-weight: 600;
        }}
        tr:hover {{
            background: #f5f5f5;
        }}
        .severity-high {{
            color: #f5576c;
            font-weight: bold;
        }}
        .severity-medium {{
            color: #ff6b6b;
            font-weight: bold;
        }}
        .severity-low {{
            color: #8fd3f4;
            font-weight: bold;
        }}
        .section {{
            margin: 40px 0;
        }}
        .section h2 {{
            color: #667eea;
            border-bottom: 2px solid #667eea;
            padding-bottom: 10px;
        }}
        .badge {{
            display: inline-block;
            padding: 4px 12px;
            border-radius: 12px;
            font-size: 0.85em;
            font-weight: 600;
        }}
        .badge-present {{
            background: #84fab0;
            color: #155724;
        }}
        .badge-missing {{
            background: #f5576c;
            color: white;
        }}
        .print-btn {{
            background: #667eea;
            color: white;
            border: none;
            padding: 12px 24px;
            font-size: 16px;
            border-radius: 6px;
            cursor: pointer;
            margin: 20px 0;
        }}
        .print-btn:hover {{
            background: #5568d3;
        }}
        .footer {{
            margin-top: 50px;
            padding-top: 20px;
            border-top: 2px solid #ddd;
            text-align: center;
            color: #666;
            font-size: 0.9em;
        }}
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>🔒 OWASP Security Scan Report</h1>
            <p class="subtitle">Automated Web Application Security Assessment</p>
        </div>
        
        <button class="print-btn no-print" onclick="window.print()">🖨️ Print to PDF</button>
        
        <div class="info-box">
            <p><strong>Target URL:</strong> {target}</p>
            <p><strong>Scan Time:</strong> {scan_time}</p>
            <p><strong>Report Generated:</strong> {datetime.now().strftime('%Y-%m-%d %H:%M:%S UTC')}</p>
            <p><strong>Scanner Version:</strong> OWASP Scanner v2.0</p>
        </div>
        
        <div class="section">
            <h2>📊 Vulnerability Summary</h2>
            <div class="summary-grid">
                <div class="summary-card">
                    <h3>{summary.get('total_vulnerabilities', 0)}</h3>
                    <p>Total Issues</p>
                </div>
                <div class="summary-card high">
                    <h3>{summary.get('high', 0)}</h3>
                    <p>High Severity</p>
                </div>
                <div class="summary-card medium">
                    <h3>{summary.get('medium', 0)}</h3>
                    <p>Medium Severity</p>
                </div>
                <div class="summary-card low">
                    <h3>{summary.get('low', 0)}</h3>
                    <p>Low Severity</p>
                </div>
            </div>
        </div>
        
        <div class="section">
            <h2>🛡️ Security Headers Analysis</h2>
            <table>
                <thead>
                    <tr>
                        <th>Header Name</th>
                        <th>Status</th>
                        <th>Description</th>
                    </tr>
                </thead>
                <tbody>
"""
    
    for header, details in security_headers.items():
        present = details.get('present', False)
        status_badge = '<span class="badge badge-present">✓ Present</span>' if present else '<span class="badge badge-missing">✗ Missing</span>'
        description = details.get('description', 'Security header')
        
        html += f"""
                    <tr>
                        <td><strong>{header}</strong></td>
                        <td>{status_badge}</td>
                        <td>{description}</td>
                    </tr>
"""
    
    html += """
                </tbody>
            </table>
        </div>
        
        <div class="section">
            <h2>🔍 SQL Injection Vulnerabilities</h2>
"""
    
    if sql_vulns:
        html += f"""
            <p>Found <strong class="severity-high">{len(sql_vulns)}</strong> potential SQL injection vulnerabilities:</p>
            <table>
                <thead>
                    <tr>
                        <th>Type</th>
                        <th>Severity</th>
                        <th>Parameter</th>
                        <th>Payload</th>
                    </tr>
                </thead>
                <tbody>
"""
        for vuln in sql_vulns[:10]:  # Limit to 10
            vuln_type = vuln.get('type', 'SQL Injection')
            severity = vuln.get('severity', 'High')
            parameter = vuln.get('parameter', 'N/A')
            payload = vuln.get('payload', 'N/A')
            
            html += f"""
                    <tr>
                        <td>{vuln_type}</td>
                        <td><span class="severity-{severity.lower()}">{severity}</span></td>
                        <td>{parameter}</td>
                        <td><code>{payload[:50]}...</code></td>
                    </tr>
"""
        html += """
                </tbody>
            </table>
"""
    else:
        html += '<p style="color: green;">✅ No SQL injection vulnerabilities detected.</p>'
    
    html += """
        </div>
        
        <div class="section">
            <h2>⚠️ Cross-Site Scripting (XSS) Vulnerabilities</h2>
"""
    
    if xss_vulns:
        html += f"""
            <p>Found <strong class="severity-medium">{len(xss_vulns)}</strong> potential XSS vulnerabilities:</p>
            <table>
                <thead>
                    <tr>
                        <th>Type</th>
                        <th>Severity</th>
                        <th>Parameter</th>
                        <th>Payload</th>
                    </tr>
                </thead>
                <tbody>
"""
        for vuln in xss_vulns[:10]:  # Limit to 10
            vuln_type = vuln.get('type', 'XSS')
            severity = vuln.get('severity', 'Medium')
            parameter = vuln.get('parameter', 'N/A')
            payload = vuln.get('payload', 'N/A')
            
            html += f"""
                    <tr>
                        <td>{vuln_type}</td>
                        <td><span class="severity-{severity.lower()}">{severity}</span></td>
                        <td>{parameter}</td>
                        <td><code>{payload[:50]}...</code></td>
                    </tr>
"""
        html += """
                </tbody>
            </table>
"""
    else:
        html += '<p style="color: green;">✅ No XSS vulnerabilities detected.</p>'
    
    html += """
        </div>
        
        <div class="section">
            <h2>💡 Recommendations</h2>
            <ul style="line-height: 2;">
                <li><strong>SQL Injection:</strong> Use parameterized queries and prepared statements</li>
                <li><strong>XSS:</strong> Implement input validation and output encoding</li>
                <li><strong>Security Headers:</strong> Configure all recommended security headers</li>
                <li><strong>HTTPS:</strong> Always use HTTPS with HSTS enabled</li>
                <li><strong>Regular Scans:</strong> Perform security scans regularly</li>
            </ul>
        </div>
        
        <div class="footer">
            <p><strong>OWASP Security Scanner v2.0</strong></p>
            <p>This report is for informational purposes only. Always obtain proper authorization before scanning.</p>
        </div>
    </div>
</body>
</html>
"""
    
    return html


@app.errorhandler(404)
def not_found(error) -> Tuple[Dict[str, str], int]:
    """Handle 404 errors"""
    return jsonify({
        'error': 'Endpoint tidak ditemukan',
        'status': 'error'
    }), 404

@app.errorhandler(500)
def internal_error(error) -> Tuple[Dict[str, str], int]:
    """Handle 500 errors"""
    return jsonify({
        'error': 'Internal server error',
        'status': 'error'
    }), 500

if __name__ == '__main__':
    from app.config import API_HOST, API_PORT, DEBUG_MODE
    from utils.helpers import print_banner
    
    print_banner()
    print("🚀 OWASP Scanner API Backend")
    print(f"📡 Running on http://{API_HOST}:{API_PORT}")
    print("⚡ Ready to scan!\n")
    print("⏱️  Scan time optimized: ~8-12 detik per website")
    print("🚀 Concurrent mode: ENABLED\n")
    
    app.run(
        host=API_HOST,
        port=API_PORT,
        debug=DEBUG_MODE
    )
