# Quick Start Guide for Windows

## 🚀 Fast Setup (5 Minutes)

### Step 1: Install Python (If Not Installed)

**Option A: Download from Python.org (Recommended)**
1. Go to https://www.python.org/downloads/
2. Download Python 3.10 or 3.11
3. **IMPORTANT:** Check "Add Python to PATH" during installation
4. Click "Install Now"
5. Close and reopen Command Prompt

**Option B: Use Windows Store**
1. Open Microsoft Store
2. Search "Python 3.11"
3. Click Install
4. Close and reopen Command Prompt

**Option C: Try Python Launcher**
- Some Windows systems have `py` command
- Try: `py --version`
- If it works, use `py` instead of `python` for all commands

### Step 2: Verify Python Installation

Open Command Prompt and type:
```cmd
python --version
```

You should see: `Python 3.x.x`

If you see an error, see `INSTALL_PYTHON.md` for detailed help.

### Step 3: Navigate to Project

```cmd
cd "C:\AI  PROJECT"
```

### Step 4: Run Setup Script (Easy Way)

```cmd
setup_windows.bat
```

This script will:
- Check Python installation
- Install all dependencies
- Verify datasets
- Guide you through next steps

### Step 5: Manual Setup (If Script Doesn't Work)

```cmd
# Upgrade pip
python -m pip install --upgrade pip

# Install dependencies
pip install -r requirements.txt

# Verify setup
python check_setup.py
```

### Step 6: Test Everything

```cmd
# Check setup
python check_setup.py

# Test datasets
python test_datasets.py

# Check dataset info
python -m mental_health_ai.utils.dataset_info
```

## 🎯 Quick Commands

```cmd
# Check Python version
python --version

# Install dependencies
pip install -r requirements.txt

# Verify setup
python check_setup.py

# Test datasets
python test_datasets.py

# Train all models
python mental_health_ai/train.py --model all

# Train specific model
python mental_health_ai/train.py --model text
python mental_health_ai/train.py --model audio
python mental_health_ai/train.py --model image

# Run web application
python mental_health_ai/web_app/app.py
```

## 🔧 Troubleshooting

### Problem: "Python was not found"

**Solution:**
1. Install Python from python.org
2. Make sure to check "Add Python to PATH"
3. Restart Command Prompt
4. Try `py --version` as alternative

### Problem: "pip is not recognized"

**Solution:**
```cmd
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

### Problem: "Module not found"

**Solution:**
```cmd
pip install -r requirements.txt
```

### Problem: TensorFlow installation fails

**Solution:**
```cmd
pip install tensorflow --upgrade
```

### Problem: Can't find datasets

**Solution:**
- Make sure archives are extracted (not just zip files)
- Check folder names: `archive (2)`, `archive (3)`, `archive (4)`
- Verify they're in the project root directory

## 📋 Checklist

- [ ] Python 3.8+ installed
- [ ] Python added to PATH
- [ ] Command Prompt restarted after Python installation
- [ ] All three archives extracted
- [ ] Dependencies installed (`pip install -r requirements.txt`)
- [ ] Setup verified (`python check_setup.py`)
- [ ] Datasets accessible (`python test_datasets.py`)

## 🎓 Next Steps

1. **Train Models:**
   ```cmd
   python mental_health_ai/train.py --model all
   ```

2. **Start Web App:**
   ```cmd
   python mental_health_ai/web_app/app.py
   ```
   Then open: http://localhost:5000

3. **Use the System:**
   - Enter text in the web interface
   - Upload audio files
   - Upload images
   - Get mental health predictions

## 💡 Tips

- Use `py` instead of `python` if `python` command doesn't work
- Create a virtual environment for isolation (optional):
  ```cmd
  python -m venv venv
  venv\Scripts\activate
  ```
- Check `SETUP_GUIDE.md` for detailed instructions
- Check `INSTALL_PYTHON.md` if Python installation fails

## 🆘 Getting Help

If you're stuck:

1. Run: `python check_setup.py` to see what's wrong
2. Check error messages carefully
3. Read `INSTALL_PYTHON.md` for Python installation help
4. Read `SETUP_GUIDE.md` for detailed setup instructions
5. Verify all datasets are extracted and in the right place

---

**Ready to start?** Run: `python check_setup.py`



