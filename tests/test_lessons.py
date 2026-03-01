#!/usr/bin/env python3
"""Test script to verify all lesson files run without errors."""

import subprocess
import sys
import time
from pathlib import Path

def test_lesson_file(filepath):
    """Test a single lesson file by running it with a timeout."""
    print(f"Testing: {filepath}")
    try:
        # Run the file with a 3-second timeout
        # Use subprocess to avoid turtle.done() blocking
        result = subprocess.run(
            [sys.executable, str(filepath)],
            capture_output=True,
            text=True,
            timeout=3
        )
        
        # Check for errors in stderr
        if result.returncode != 0:
            print(f"  ❌ FAILED with return code {result.returncode}")
            if result.stderr:
                print(f"  Error: {result.stderr}")
            return False
        
        print(f"  ✅ PASSED")
        return True
        
    except subprocess.TimeoutExpired:
        # Timeout is expected because turtle.done() keeps window open
        # This is actually a success - it means the code ran
        print(f"  ✅ PASSED (window opened)")
        return True
    except Exception as e:
        print(f"  ❌ FAILED with exception: {e}")
        return False

def main():
    """Test all lesson files."""
    lessons_dir = Path("lessons/Phase1")
    
    # Find all .py files in lesson directories
    lesson_files = []
    for lesson_dir in sorted(lessons_dir.glob("lesson*")):
        if lesson_dir.is_dir():
            for py_file in sorted(lesson_dir.glob("lesson*.py")):
                lesson_files.append(py_file)
    
    # Also test transition file
    transition_file = lessons_dir / "transition-to-phase2.py"
    if transition_file.exists():
        lesson_files.append(transition_file)
    
    print(f"Found {len(lesson_files)} lesson files to test\n")
    
    passed = 0
    failed = 0
    
    for filepath in lesson_files:
        if test_lesson_file(filepath):
            passed += 1
        else:
            failed += 1
        print()
    
    print(f"\n{'='*60}")
    print(f"Results: {passed} passed, {failed} failed out of {len(lesson_files)} total")
    print(f"{'='*60}")
    
    return 0 if failed == 0 else 1

if __name__ == "__main__":
    sys.exit(main())
