"""
Helper Utilities
"""
from colorama import Fore, Style, init
from typing import Any

# Inisialisasi colorama
init(autoreset=True)

def print_banner() -> None:
    """Cetak banner aplikasi"""
    banner = f"""
{Fore.CYAN}╔══════════════════════════════════════════════════╗
║     PEMINDAI KEAMANAN WEB OTOMATIS OWASP         ║
║           🔒 Security Scanner v2.0 🔒            ║
╚══════════════════════════════════════════════════╝{Style.RESET_ALL}
    """
    print(banner)

def print_success(message: str) -> None:
    """Print pesan sukses"""
    print(f"{Fore.GREEN}[✓] {message}{Style.RESET_ALL}")

def print_error(message: str) -> None:
    """Print pesan error"""
    print(f"{Fore.RED}[✗] {message}{Style.RESET_ALL}")

def print_warning(message: str) -> None:
    """Print pesan warning"""
    print(f"{Fore.YELLOW}[⚠] {message}{Style.RESET_ALL}")

def print_info(message: str) -> None:
    """Print pesan info"""
    print(f"{Fore.CYAN}[ℹ] {message}{Style.RESET_ALL}")

def format_severity(severity: str) -> str:
    """
    Format severity dengan warna
    
    Args:
        severity: Level severity
        
    Returns:
        Formatted string
    """
    severity_map = {
        'Tinggi': Fore.RED,
        'Medium': Fore.YELLOW,
        'Rendah': Fore.GREEN,
        'High': Fore.RED,
        'Low': Fore.GREEN
    }
    
    color = severity_map.get(severity, Fore.WHITE)
    return f"{color}{severity}{Style.RESET_ALL}"
