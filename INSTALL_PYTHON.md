# How to Install Python on Windows

## Problem
You're seeing: `Python was not found; run without arguments to install from the Microsoft Store`

This means Python is either:
1. Not installed on your system
2. Not added to your system PATH
3. Installed but Command Prompt can't find it

## Solution: Install Python

### Method 1: Official Python Website (Recommended)

1. **Download Python:**
   - Go to https://www.python.org/downloads/
   - Click "Download Python 3.x.x" (latest version, 3.8 or higher)

2. **Install Python:**
   - Run the downloaded installer
   - **IMPORTANT:** Check the box "Add Python to PATH" at the bottom
   - Click "Install Now"
   - Wait for installation to complete

3. **Verify Installation:**
   - Close and reopen Command Prompt
   - Type: `python --version`
   - You should see: `Python 3.x.x`

### Method 2: Microsoft Store (Alternative)

1. Open Microsoft Store
2. Search for "Python"
3. Install "Python 3.11" or "Python 3.10"
4. After installation, reopen Command Prompt
5. Verify: `python --version`

### Method 3: Using `py` Launcher (Windows)

Windows sometimes has a Python launcher that works even if `python` doesn't:

1. Try: `py --version`
2. If this works, you can use `py` instead of `python` for all commands:
   ```cmd
   py -m pip install -r requirements.txt
   py mental_health_ai/train.py --model all
   ```

## Troubleshooting

### If Python is installed but not found:

1. **Check if Python is actually installed:**
   - Press `Win + R`
   - Type: `appwiz.cpl` and press Enter
   - Look for "Python" in the list

2. **Add Python to PATH manually:**
   - Find where Python is installed (usually `C:\Python3x\` or `C:\Users\YourName\AppData\Local\Programs\Python\Python3x\`)
   - Add these to System PATH:
     - `C:\Python3x\`
     - `C:\Python3x\Scripts\`
   - Restart Command Prompt

3. **Check PATH:**
   ```cmd
   echo %PATH%
   ```
   Look for Python paths in the output

### If you see "py" works but "python" doesn't:

You can use `py` command instead:
- `py --version` instead of `python --version`
- `py -m pip install` instead of `pip install`
- `py script.py` instead of `python script.py`

## After Installing Python

1. **Verify installation:**
   ```cmd
   python --version
   ```

2. **Upgrade pip:**
   ```cmd
   python -m pip install --upgrade pip
   ```

3. **Install project dependencies:**
   ```cmd
   pip install -r requirements.txt
   ```

4. **Run setup check:**
   ```cmd
   python check_setup.py
   ```

## Quick Test

After installing Python, test it:

```cmd
python --version
python -c "print('Python is working!')"
```

If both commands work, Python is installed correctly!

## Still Having Issues?

1. **Restart your computer** after installation
2. **Close and reopen Command Prompt** (PATH changes require this)
3. **Try using `py` instead of `python`**
4. **Check Windows Defender/Antivirus** - sometimes they block Python
5. **Install as Administrator** - right-click installer, "Run as administrator"

## Next Steps

Once Python is installed:

1. ✅ Verify: `python --version`
2. ✅ Install dependencies: `pip install -r requirements.txt`
3. ✅ Check setup: `python check_setup.py`
4. ✅ Test datasets: `python test_datasets.py`
5. ✅ Train models: `python mental_health_ai/train.py --model all`

## Alternative: Use Anaconda

If you prefer a package manager:

1. Download Anaconda: https://www.anaconda.com/download
2. Install Anaconda (includes Python)
3. Open "Anaconda Prompt" instead of Command Prompt
4. Navigate to project: `cd "C:\AI  PROJECT"`
5. Install dependencies: `pip install -r requirements.txt`

---

**Need Help?** Check the error message and search for it online, or verify your Python installation path.



