#!/usr/bin/env python3
"""
Project Setup Script
====================

This script helps set up the E-commerce Chatbot project for first-time use.
It will:
- Create necessary data files
- Verify configuration
- Check dependencies
- Provide setup instructions

Usage:
    python setup_project.py
"""

import os
import sys
import json
from pathlib import Path
import shutil


def print_banner():
    """Print setup banner"""
    banner = """
╔═══════════════════════════════════════════════════════════╗
║                                                           ║
║       E-commerce Chatbot - Setup Script                  ║
║                                                           ║
╚═══════════════════════════════════════════════════════════╝
    """
    print(banner)


def check_python_version():
    """Check if Python version is compatible"""
    print("📌 Checking Python version...")
    version = sys.version_info
    
    if version.major < 3 or (version.major == 3 and version.minor < 8):
        print(f"❌ Python {version.major}.{version.minor} detected")
        print("❌ Python 3.8 or higher is required")
        return False
    
    print(f"✅ Python {version.major}.{version.minor}.{version.micro} detected")
    return True


def create_data_files():
    """Create empty data files if they don't exist"""
    print("\n📁 Creating data files...")
    
    data_files = {
        'interactions.json': {},
        'leads.json': {},
        'orders.json': {}
    }
    
    for filename, default_content in data_files.items():
        file_path = Path(filename)
        
        if file_path.exists():
            print(f"  ℹ️  {filename} already exists")
        else:
            with open(file_path, 'w', encoding='utf-8') as f:
                json.dump(default_content, f, indent=2, ensure_ascii=False)
            print(f"  ✅ Created {filename}")


def create_env_file():
    """Create .env file from template if it doesn't exist"""
    print("\n🔐 Setting up environment file...")
    
    if Path('.env').exists():
        print("  ℹ️  .env file already exists")
        return
    
    if not Path('.env.example').exists():
        print("  ⚠️  .env.example not found")
        return
    
    shutil.copy('.env.example', '.env')
    print("  ✅ Created .env from template")
    print("  ⚠️  Please edit .env and add your API keys!")


def create_logs_directory():
    """Create logs directory if it doesn't exist"""
    print("\n📝 Setting up logs directory...")
    
    logs_dir = Path('logs')
    if logs_dir.exists():
        print("  ℹ️  logs/ directory already exists")
    else:
        logs_dir.mkdir()
        print("  ✅ Created logs/ directory")


def check_requirements():
    """Check if requirements.txt exists and show installation command"""
    print("\n📦 Checking dependencies...")
    
    if not Path('requirements.txt').exists():
        print("  ❌ requirements.txt not found")
        return False
    
    print("  ✅ requirements.txt found")
    print("\n  To install dependencies, run:")
    print("  $ pip install -r requirements.txt")
    print("\n  Or to install in a virtual environment:")
    print("  $ python -m venv venv")
    print("  $ source venv/bin/activate  # Linux/Mac")
    print("  $ venv\\Scripts\\activate     # Windows")
    print("  $ pip install -r requirements.txt")
    
    return True


def verify_config():
    """Verify config.py exists and check for default values"""
    print("\n⚙️  Verifying configuration...")
    
    if not Path('config.py').exists():
        print("  ❌ config.py not found")
        return False
    
    print("  ✅ config.py found")
    
    try:
        import config
        
        # Check for default values that should be changed
        warnings = []
        
        if hasattr(config, 'DASHBOARD_CONFIG'):
            dashboard = config.DASHBOARD_CONFIG
            if dashboard.get('admin_password') == 'change_this':
                warnings.append("  ⚠️  Default admin password in DASHBOARD_CONFIG")
        
        if hasattr(config, 'SECURITY_CONFIG'):
            security = config.SECURITY_CONFIG
            if 'your_company_api_key' in security.get('allowed_api_keys', []):
                warnings.append("  ⚠️  Default API key in SECURITY_CONFIG")
        
        if warnings:
            print("\n  Security warnings:")
            for warning in warnings:
                print(warning)
            print("  ⚠️  Please update config.py with your values!")
        
        return True
        
    except Exception as e:
        print(f"  ❌ Error loading config: {e}")
        return False


def verify_products():
    """Check if products.json has data"""
    print("\n🛍️  Checking product catalog...")
    
    if not Path('products.json').exists():
        print("  ❌ products.json not found")
        return False
    
    try:
        with open('products.json', 'r', encoding='utf-8') as f:
            products = json.load(f)
        
        if not products or len(products) == 0:
            print("  ⚠️  products.json is empty")
            print("  ⚠️  Add your products to products.json")
            return False
        
        print(f"  ✅ Found {len(products)} products")
        return True
        
    except Exception as e:
        print(f"  ❌ Error reading products.json: {e}")
        return False


def show_next_steps():
    """Show next steps for the user"""
    print("\n" + "="*60)
    print("📚 Next Steps")
    print("="*60)
    
    steps = [
        ("1. Install Dependencies", [
            "pip install -r requirements.txt"
        ]),
        ("2. Configure Environment", [
            "Edit .env file with your API keys:",
            "  - FACEBOOK_PAGE_ACCESS_TOKEN",
            "  - INSTAGRAM_ACCESS_TOKEN",
            "  - WHATSAPP_ACCESS_TOKEN"
        ]),
        ("3. Customize Configuration", [
            "Edit config.py with your store details:",
            "  - Store name and contact info",
            "  - Shipping configuration",
            "  - Payment methods",
            "  - Business hours"
        ]),
        ("4. Add Products", [
            "Edit products.json with your product catalog",
            "See existing products as examples"
        ]),
        ("5. Run the Application", [
            "python app.py",
            "Or for web interface: python gradio_app.py"
        ]),
        ("6. Test the Bot", [
            "python test_chatbot.py",
            "Or test via API at http://localhost:5000"
        ])
    ]
    
    for title, instructions in steps:
        print(f"\n{title}:")
        for instruction in instructions:
            if instruction.startswith("  "):
                print(f"    {instruction}")
            else:
                print(f"  {instruction}")
    
    print("\n" + "="*60)
    print("📖 Documentation")
    print("="*60)
    print("  README.md              - Main documentation")
    print("  QUICK_START.md         - Quick start guide")
    print("  PROJECT_STRUCTURE.md   - Project organization")
    print("  API_DOCUMENTATION.md   - API reference")
    print("  TROUBLESHOOTING.md     - Common issues")
    print("  CONTRIBUTING.md        - How to contribute")
    
    print("\n" + "="*60)
    print("🎉 Setup Complete!")
    print("="*60)
    print("Your E-commerce Chatbot is ready to be configured and run!")
    print()


def main():
    """Main setup function"""
    print_banner()
    
    # Change to script directory
    script_dir = Path(__file__).parent
    os.chdir(script_dir)
    
    # Run setup steps
    steps = [
        ("Python Version Check", check_python_version),
        ("Create Data Files", lambda: (create_data_files(), True)[1]),
        ("Setup Environment File", lambda: (create_env_file(), True)[1]),
        ("Create Logs Directory", lambda: (create_logs_directory(), True)[1]),
        ("Check Requirements", check_requirements),
        ("Verify Configuration", verify_config),
        ("Verify Products", verify_products),
    ]
    
    all_passed = True
    for step_name, step_func in steps:
        try:
            result = step_func()
            if not result:
                all_passed = False
        except Exception as e:
            print(f"\n❌ Error in {step_name}: {e}")
            all_passed = False
    
    # Show next steps
    show_next_steps()
    
    if not all_passed:
        print("⚠️  Some setup steps had warnings. Please review them above.")
        return 1
    
    return 0


if __name__ == '__main__':
    sys.exit(main())
