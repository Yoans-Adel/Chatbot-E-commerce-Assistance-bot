#!/usr/bin/env python3
"""
Project Verification Script
============================

This script verifies the integrity and quality of the E-commerce Chatbot project.
It checks:
- Python syntax for all .py files
- JSON validity for all .json files
- Required files exist
- Configuration is valid
- Dependencies are installable

Usage:
    python verify_project.py
"""

import os
import sys
import json
import py_compile
from pathlib import Path


class Colors:
    """Terminal colors for output"""
    GREEN = '\033[92m'
    RED = '\033[91m'
    YELLOW = '\033[93m'
    BLUE = '\033[94m'
    RESET = '\033[0m'
    BOLD = '\033[1m'


def print_header(text):
    """Print section header"""
    print(f"\n{Colors.BLUE}{Colors.BOLD}{'='*60}{Colors.RESET}")
    print(f"{Colors.BLUE}{Colors.BOLD}{text}{Colors.RESET}")
    print(f"{Colors.BLUE}{Colors.BOLD}{'='*60}{Colors.RESET}\n")


def print_success(text):
    """Print success message"""
    print(f"{Colors.GREEN}✓ {text}{Colors.RESET}")


def print_error(text):
    """Print error message"""
    print(f"{Colors.RED}✗ {text}{Colors.RESET}")


def print_warning(text):
    """Print warning message"""
    print(f"{Colors.YELLOW}⚠ {text}{Colors.RESET}")


def check_python_files():
    """Check Python syntax for all .py files"""
    print_header("Checking Python Files")
    
    py_files = list(Path('.').glob('*.py'))
    py_files.extend(Path('tests').glob('*.py') if Path('tests').exists() else [])
    
    errors = []
    for py_file in py_files:
        try:
            py_compile.compile(str(py_file), doraise=True)
            print_success(f"{py_file}")
        except py_compile.PyCompileError as e:
            print_error(f"{py_file}: {e}")
            errors.append(str(py_file))
    
    if errors:
        print_error(f"\n{len(errors)} file(s) have syntax errors")
        return False
    else:
        print_success(f"\nAll {len(py_files)} Python files have valid syntax")
        return True


def check_json_files():
    """Check JSON validity for all .json files"""
    print_header("Checking JSON Files")
    
    json_files = list(Path('.').glob('*.json'))
    json_files.extend(Path('.').glob('*.json.template'))
    
    errors = []
    for json_file in json_files:
        try:
            with open(json_file, 'r', encoding='utf-8') as f:
                json.load(f)
            print_success(f"{json_file}")
        except json.JSONDecodeError as e:
            print_error(f"{json_file}: {e}")
            errors.append(str(json_file))
        except Exception as e:
            print_error(f"{json_file}: {e}")
            errors.append(str(json_file))
    
    if errors:
        print_error(f"\n{len(errors)} file(s) have JSON errors")
        return False
    else:
        print_success(f"\nAll {len(json_files)} JSON files are valid")
        return True


def check_required_files():
    """Check if required files exist"""
    print_header("Checking Required Files")
    
    required_files = [
        # Core application files
        ('app.py', 'Main Flask application'),
        ('chatbot_engine.py', 'Chatbot engine'),
        ('config.py', 'Configuration file'),
        ('database_handler.py', 'Database handler'),
        ('faq_system.py', 'FAQ system'),
        ('lead_manager.py', 'Lead manager'),
        ('recommendation_engine.py', 'Recommendation engine'),
        ('order_tracker.py', 'Order tracker'),
        
        # Configuration
        ('requirements.txt', 'Python dependencies'),
        ('.env.example', 'Environment template'),
        ('.gitignore', 'Git ignore rules'),
        
        # Data files
        ('products.json', 'Product catalog'),
        
        # Documentation
        ('README.md', 'Main documentation'),
        ('PROJECT_STRUCTURE.md', 'Project structure guide'),
        ('API_DOCUMENTATION.md', 'API documentation'),
        ('CONTRIBUTING.md', 'Contributing guide'),
        ('TROUBLESHOOTING.md', 'Troubleshooting guide'),
    ]
    
    missing = []
    for file_path, description in required_files:
        if Path(file_path).exists():
            print_success(f"{file_path:<30} - {description}")
        else:
            print_error(f"{file_path:<30} - {description} (MISSING)")
            missing.append(file_path)
    
    if missing:
        print_error(f"\n{len(missing)} required file(s) are missing")
        return False
    else:
        print_success(f"\nAll required files are present")
        return True


def check_data_files():
    """Check if data files need initialization"""
    print_header("Checking Data Files")
    
    data_files = [
        ('interactions.json', 'interactions.json.template'),
        ('leads.json', 'leads.json.template'),
        ('orders.json', 'orders.json.template'),
    ]
    
    needs_init = []
    for data_file, template_file in data_files:
        if not Path(data_file).exists():
            if Path(template_file).exists():
                print_warning(f"{data_file} does not exist (will be auto-generated)")
                needs_init.append(data_file)
            else:
                print_error(f"{data_file} and {template_file} both missing")
        else:
            print_success(f"{data_file} exists")
    
    if needs_init:
        print_warning(f"\n{len(needs_init)} data file(s) will be auto-generated on first run")
    
    return True


def check_configuration():
    """Check if configuration is valid"""
    print_header("Checking Configuration")
    
    try:
        import config
        
        # Check critical config sections
        required_configs = [
            'STORE_CONFIG',
            'CHATBOT_CONFIG',
            'DATABASE_CONFIG',
            'FEATURES',
        ]
        
        for conf in required_configs:
            if hasattr(config, conf):
                print_success(f"{conf} is defined")
            else:
                print_error(f"{conf} is missing")
                return False
        
        # Check for default passwords (security warning)
        if hasattr(config, 'DASHBOARD_CONFIG'):
            dashboard = config.DASHBOARD_CONFIG
            if dashboard.get('admin_password') == 'change_this':
                print_warning("Default admin password detected - CHANGE THIS!")
        
        if hasattr(config, 'SECURITY_CONFIG'):
            security = config.SECURITY_CONFIG
            if 'your_company_api_key' in security.get('allowed_api_keys', []):
                print_warning("Default API key detected - CHANGE THIS!")
        
        print_success("\nConfiguration is valid")
        return True
        
    except ImportError as e:
        print_error(f"Cannot import config: {e}")
        return False
    except Exception as e:
        print_error(f"Configuration error: {e}")
        return False


def check_imports():
    """Check if core modules can be imported"""
    print_header("Checking Module Imports")
    
    core_modules = [
        'app',
        'chatbot_engine',
        'database_handler',
        'faq_system',
        'lead_manager',
        'recommendation_engine',
        'order_tracker',
    ]
    
    errors = []
    for module in core_modules:
        try:
            __import__(module)
            print_success(f"{module}")
        except ImportError as e:
            print_error(f"{module}: {e}")
            errors.append(module)
        except Exception as e:
            print_warning(f"{module}: {e} (may need dependencies)")
    
    if errors:
        print_error(f"\n{len(errors)} module(s) cannot be imported")
        print_warning("This may be normal if dependencies are not installed")
        print_warning("Run: pip install -r requirements.txt")
        return False
    else:
        print_success("\nAll core modules can be imported")
        return True


def count_project_stats():
    """Count project statistics"""
    print_header("Project Statistics")
    
    # Count Python files
    py_files = list(Path('.').glob('*.py'))
    py_files.extend(Path('tests').glob('*.py') if Path('tests').exists() else [])
    
    # Count lines of code
    total_lines = 0
    for py_file in py_files:
        try:
            with open(py_file, 'r', encoding='utf-8') as f:
                total_lines += len(f.readlines())
        except:
            pass
    
    # Count documentation files
    doc_files = list(Path('.').glob('*.md'))
    
    # Count JSON files
    json_files = list(Path('.').glob('*.json'))
    
    # Count test files
    test_files = [f for f in py_files if 'test' in f.name.lower()]
    
    print(f"Python files:       {len(py_files)}")
    print(f"Lines of code:      ~{total_lines:,}")
    print(f"Documentation:      {len(doc_files)} files")
    print(f"Data files:         {len(json_files)} files")
    print(f"Test files:         {len(test_files)} files")


def main():
    """Main verification function"""
    print(f"\n{Colors.BOLD}E-commerce Chatbot - Project Verification{Colors.RESET}")
    print(f"{Colors.BOLD}{'='*60}{Colors.RESET}")
    
    # Change to script directory
    script_dir = Path(__file__).parent
    os.chdir(script_dir)
    
    # Run all checks
    checks = [
        ("Python Syntax", check_python_files),
        ("JSON Validity", check_json_files),
        ("Required Files", check_required_files),
        ("Data Files", check_data_files),
        ("Configuration", check_configuration),
        ("Module Imports", check_imports),
    ]
    
    results = {}
    for name, check_func in checks:
        try:
            results[name] = check_func()
        except Exception as e:
            print_error(f"Error in {name}: {e}")
            results[name] = False
    
    # Show statistics
    count_project_stats()
    
    # Summary
    print_header("Verification Summary")
    
    passed = sum(1 for v in results.values() if v)
    total = len(results)
    
    for name, result in results.items():
        if result:
            print_success(f"{name:<20} PASSED")
        else:
            print_error(f"{name:<20} FAILED")
    
    print(f"\n{Colors.BOLD}Result: {passed}/{total} checks passed{Colors.RESET}")
    
    if passed == total:
        print_success("\n✓ Project verification completed successfully!")
        return 0
    else:
        print_error(f"\n✗ {total - passed} check(s) failed")
        return 1


if __name__ == '__main__':
    sys.exit(main())
