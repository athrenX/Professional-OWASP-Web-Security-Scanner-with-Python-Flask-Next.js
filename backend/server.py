"""
Server Entry Point
"""
import sys
from pathlib import Path

# Add backend to path
backend_dir = Path(__file__).parent
sys.path.insert(0, str(backend_dir))

from app.api import app
from app.config import API_HOST, API_PORT, DEBUG_MODE
from utils.helpers import print_banner

if __name__ == '__main__':
    print_banner()
    print("🚀 OWASP Scanner API Backend v2.0")
    print(f"📡 Server: http://{API_HOST}:{API_PORT}")
    print("⚡ Optimized & Ready!\n")
    print("✨ Features:")
    print("   • Concurrent scanning (3x faster)")
    print("   • Smart payload selection")
    print("   • Type-safe code")
    print("   • Clean architecture\n")
    
    app.run(
        host=API_HOST,
        port=API_PORT,
        debug=DEBUG_MODE
    )
