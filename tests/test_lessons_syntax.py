#!/usr/bin/env python3
"""Test script to verify all lesson files have valid syntax and structure."""

import ast
import sys
from pathlib import Path

def check_lesson_file(filepath):
    """Check a lesson file for syntax, structure, and requirements."""
    print(f"Checking: {filepath.name}")
    
    issues = []
    
    try:
        # Read the file
        content = filepath.read_text(encoding='utf-8')
        
        # Check 1: Valid Python syntax
        try:
            ast.parse(content)
        except SyntaxError as e:
            issues.append(f"Syntax error: {e}")
            return issues
        
        # Check 2: Has emoji comments
        if not any(c for c in content if ord(c) > 127):  # Simple emoji check
            issues.append("No emoji comments found")
        
        # Check 3: Imports turtle
        if "import turtle" not in content:
            issues.append("Missing 'import turtle'")
        
        # Check 4: Ends with turtle.done()
        if "turtle.done()" not in content:
            issues.append("Missing 'turtle.done()'")
        
        # Check 5: No complex syntax (basic check)
        tree = ast.parse(content)
        for node in ast.walk(tree):
            # Check for list comprehensions
            if isinstance(node, ast.ListComp):
                issues.append("Contains list comprehension (too complex)")
            # Check for lambda
            if isinstance(node, ast.Lambda):
                issues.append("Contains lambda function (too complex)")
            # Check for decorators
            if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)) and node.decorator_list:
                issues.append("Contains decorators (too complex)")
        
        # Check 6: File is reasonably short (< 100 lines)
        line_count = len(content.split('\n'))
        if line_count > 100:
            issues.append(f"File too long ({line_count} lines, should be < 100)")
        
        if not issues:
            print(f"  ✅ PASSED")
        else:
            print(f"  ⚠️  Issues found:")
            for issue in issues:
                print(f"     - {issue}")
        
        return issues
        
    except Exception as e:
        issues.append(f"Exception: {e}")
        print(f"  ❌ FAILED: {e}")
        return issues

def main():
    """Check all lesson files."""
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
    
    print(f"Found {len(lesson_files)} lesson files to check\n")
    
    all_issues = {}
    
    for filepath in lesson_files:
        issues = check_lesson_file(filepath)
        if issues:
            all_issues[filepath.name] = issues
        print()
    
    print(f"\n{'='*60}")
    if not all_issues:
        print(f"✅ All {len(lesson_files)} lesson files passed!")
    else:
        print(f"⚠️  {len(all_issues)} files have issues:")
        for filename, issues in all_issues.items():
            print(f"\n{filename}:")
            for issue in issues:
                print(f"  - {issue}")
    print(f"{'='*60}")
    
    return 0 if not all_issues else 1

if __name__ == "__main__":
    sys.exit(main())
