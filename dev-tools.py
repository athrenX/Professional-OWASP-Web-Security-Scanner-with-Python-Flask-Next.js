#!/usr/bin/env python3
"""
Development Tools Script
Run tests, type checking, linting, and formatting
"""
import sys
import subprocess
from pathlib import Path


def run_command(cmd: list, description: str) -> bool:
    """Run a command and return success status"""
    print(f"\n{'='*60}")
    print(f"🔧 {description}")
    print(f"{'='*60}")
    
    try:
        result = subprocess.run(cmd, check=True, cwd=Path(__file__).parent)
        print(f"✓ {description} - PASSED")
        return True
    except subprocess.CalledProcessError as e:
        print(f"✗ {description} - FAILED")
        return False


def main():
    """Run all development tools"""
    print("\n" + "="*60)
    print("🚀 OWASP Scanner - Development Tools")
    print("="*60)
    
    passed = 0
    failed = 0
    
    # 1. Run tests
    if run_command(
        ["python", "-m", "pytest", "tests/", "-v"],
        "Running Unit Tests"
    ):
        passed += 1
    else:
        failed += 1
    
    # 2. Type checking
    if run_command(
        ["mypy", "backend/"],
        "Type Checking (mypy)"
    ):
        passed += 1
    else:
        failed += 1
    
    # 3. Linting
    if run_command(
        ["flake8", "backend/"],
        "Code Linting (flake8)"
    ):
        passed += 1
    else:
        failed += 1
    
    # 4. Code formatting check
    if run_command(
        ["black", "--check", "backend/"],
        "Code Formatting Check (black)"
    ):
        passed += 1
    else:
        failed += 1
        print("\n💡 Tip: Run 'black backend/' to auto-format code")
    
    # Summary
    print("\n" + "="*60)
    print("📊 SUMMARY")
    print("="*60)
    print(f"✓ Passed: {passed}")
    print(f"✗ Failed: {failed}")
    print("="*60)
    
    if failed == 0:
        print("\n🎉 All checks passed! Code is clean!")
        return 0
    else:
        print(f"\n⚠️  {failed} check(s) failed. Please fix before committing.")
        return 1


if __name__ == "__main__":
    sys.exit(main())
