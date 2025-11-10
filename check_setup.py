"""
Setup Verification Script
Checks if everything is set up correctly
"""

import sys
import os

def check_python_version():
    """Check Python version"""
    print("=" * 70)
    print("CHECKING PYTHON VERSION")
    print("=" * 70)
    
    try:
        version = sys.version_info
        print(f"Python Version: {version.major}.{version.minor}.{version.micro}")
        print(f"Python Path: {sys.executable}")
        
        if version.major == 3:
            if 8 <= version.minor <= 12:
                print("✅ Python version is compatible (3.8-3.12)")
                print("   Full TensorFlow support available")
                return True
            elif version.minor == 13:
                print("⚠️  Python 3.13 - TensorFlow support is limited")
                print("   Consider using Python 3.11 or 3.12 for best compatibility")
                print("   You may need TensorFlow 2.16+ or nightly builds")
                return True  # Allow but warn
            elif version.minor >= 14:
                print("⚠️  Python 3.14+ - TensorFlow may not be fully supported")
                print("   TensorFlow officially supports Python 3.8-3.12")
                print("   Recommendation: Install Python 3.11 or 3.12")
                print("   See PYTHON_VERSION_WARNING.md for solutions")
                return True  # Allow but warn
            else:
                print("❌ Python 3.8 or higher is required")
                print(f"   Current version: {version.major}.{version.minor}.{version.micro}")
                return False
        else:
            print("❌ Python 3.x is required")
            print(f"   Current version: {version.major}.{version.minor}.{version.micro}")
            return False
    except Exception as e:
        print(f"❌ Error checking Python version: {str(e)}")
        print("\n⚠️  Python may not be installed or not in PATH")
        print("   Please install Python from: https://www.python.org/downloads/")
        print("   See INSTALL_PYTHON.md for detailed instructions")
        return False

def check_dependencies():
    """Check if required packages are installed"""
    print("\n" + "=" * 70)
    print("CHECKING DEPENDENCIES")
    print("=" * 70)
    
    required_packages = {
        'numpy': 'numpy',
        'pandas': 'pandas',
        'sklearn': 'scikit-learn',
        'tensorflow': 'tensorflow',
        'librosa': 'librosa',
        'cv2': 'opencv-python',
        'PIL': 'Pillow',
        'flask': 'Flask',
        'matplotlib': 'matplotlib',
        'seaborn': 'seaborn'
    }
    
    missing = []
    installed = []
    
    for module_name, package_name in required_packages.items():
        try:
            __import__(module_name)
            print(f"✅ {package_name}")
            installed.append(package_name)
        except ImportError:
            print(f"❌ {package_name} - NOT INSTALLED")
            missing.append(package_name)
    
    if missing:
        print(f"\n⚠️  Missing packages: {', '.join(missing)}")
        print("Install with: pip install -r requirements.txt")
        return False
    else:
        print("\n✅ All dependencies installed!")
        return True

def check_datasets():
    """Check if datasets are available"""
    print("\n" + "=" * 70)
    print("CHECKING DATASETS")
    print("=" * 70)
    
    base_dir = os.path.dirname(os.path.abspath(__file__))
    
    datasets = {
        "archive (2)": {
            "path": os.path.join(base_dir, "archive (2)"),
            "file": "data_to_be_cleansed.csv",
            "type": "Text (CSV)"
        },
        "archive (3)": {
            "path": os.path.join(base_dir, "archive (3)"),
            "file": None,
            "type": "Audio (WAV)"
        },
        "archive (4)": {
            "path": os.path.join(base_dir, "archive (4)"),
            "file": None,
            "type": "Image (JPG)"
        }
    }
    
    all_found = True
    
    for name, info in datasets.items():
        if os.path.exists(info["path"]):
            print(f"✅ {name} - {info['type']}")
            if info["file"]:
                file_path = os.path.join(info["path"], info["file"])
                if os.path.exists(file_path):
                    print(f"   ✅ {info['file']} found")
                else:
                    print(f"   ❌ {info['file']} not found")
                    all_found = False
        else:
            print(f"❌ {name} - NOT FOUND")
            print(f"   Expected at: {info['path']}")
            all_found = False
    
    if not all_found:
        print("\n⚠️  Some datasets are missing. Make sure all archives are extracted.")
        return False
    else:
        print("\n✅ All datasets found!")
        return True

def check_project_structure():
    """Check if project structure is correct"""
    print("\n" + "=" * 70)
    print("CHECKING PROJECT STRUCTURE")
    print("=" * 70)
    
    base_dir = os.path.dirname(os.path.abspath(__file__))
    
    required_files = [
        "requirements.txt",
        "README.md",
        "mental_health_ai/config.py",
        "mental_health_ai/train.py",
        "mental_health_ai/web_app/app.py"
    ]
    
    all_found = True
    
    for file_path in required_files:
        full_path = os.path.join(base_dir, file_path)
        if os.path.exists(full_path):
            print(f"✅ {file_path}")
        else:
            print(f"❌ {file_path} - NOT FOUND")
            all_found = False
    
    if all_found:
        print("\n✅ Project structure is correct!")
    else:
        print("\n⚠️  Some project files are missing.")
    
    return all_found

def main():
    """Run all checks"""
    print("\n" + "=" * 70)
    print("MENTAL HEALTH AI - SETUP VERIFICATION")
    print("=" * 70)
    print()
    
    results = {
        "Python Version": check_python_version(),
        "Dependencies": check_dependencies(),
        "Datasets": check_datasets(),
        "Project Structure": check_project_structure()
    }
    
    print("\n" + "=" * 70)
    print("SUMMARY")
    print("=" * 70)
    
    for check_name, passed in results.items():
        status = "✅ PASS" if passed else "❌ FAIL"
        print(f"{check_name}: {status}")
    
    all_passed = all(results.values())
    
    print("\n" + "=" * 70)
    if all_passed:
        print("✅ ALL CHECKS PASSED! You're ready to start!")
        print("\nNext steps:")
        print("1. Run: python test_datasets.py")
        print("2. Train models: python mental_health_ai/train.py --model all")
        print("3. Start web app: python mental_health_ai/web_app/app.py")
    else:
        print("⚠️  SOME CHECKS FAILED")
        print("\nPlease fix the issues above before proceeding.")
        print("See SETUP_GUIDE.md for detailed instructions.")
    print("=" * 70)

if __name__ == "__main__":
    main()

