# Python Version Compatibility Warning

## Issue

You're using **Python 3.14.0**, but TensorFlow (the main deep learning framework used in this project) currently supports **Python 3.8 through 3.12**.

## Solutions

### Option 1: Install Python 3.11 or 3.12 (Recommended)

**Best solution for stability and compatibility:**

1. **Download Python 3.11 or 3.12:**
   - Python 3.11: https://www.python.org/downloads/release/python-3110/
   - Python 3.12: https://www.python.org/downloads/release/python-3120/

2. **Install alongside Python 3.14:**
   - During installation, check "Add Python to PATH"
   - Python 3.11/3.12 will be installed in a separate directory
   - You can use it with: `py -3.11` or `py -3.12`

3. **Use the compatible version:**
   ```cmd
   py -3.11 -m pip install -r requirements.txt
   py -3.11 mental_health_ai/train.py --model all
   ```

### Option 2: Use TensorFlow Nightly Build (Advanced)

For Python 3.14, you can try TensorFlow nightly builds:

```cmd
pip install tf-nightly
```

**Note:** Nightly builds may be unstable and are not recommended for production.

### Option 3: Use PyTorch Instead (Alternative)

If TensorFlow continues to have issues, you can modify the code to use PyTorch:

1. Install PyTorch:
   ```cmd
   pip install torch torchvision torchaudio
   ```

2. The models would need to be rewritten for PyTorch (this is a significant change).

### Option 4: Use Python Virtual Environment with 3.11/3.12

Create a virtual environment with a specific Python version:

```cmd
# If you have Python 3.11 installed
py -3.11 -m venv venv

# Activate virtual environment
venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

## Recommended Action

**Install Python 3.11 or 3.12** and use it for this project. This ensures:
- Full TensorFlow support
- Stable dependencies
- Better compatibility with all packages

## Quick Fix

1. Download Python 3.11: https://www.python.org/downloads/release/python-3110/
2. Install it (check "Add Python to PATH")
3. Use it:
   ```cmd
   py -3.11 -m pip install -r requirements.txt
   py -3.11 check_setup.py
   ```

## Check Your Python Version

```cmd
python --version
py --version
py -3.11 --version
py -3.12 --version
```

## Why This Matters

- **TensorFlow 2.10-2.15**: Supports Python 3.8-3.11
- **TensorFlow 2.16+**: May support Python 3.12
- **TensorFlow**: Does not yet support Python 3.13 or 3.14

Using Python 3.11 or 3.12 ensures you can use the stable, well-tested TensorFlow versions.

## After Installing Compatible Python

1. Install dependencies:
   ```cmd
   py -3.11 -m pip install -r requirements.txt
   ```

2. Verify setup:
   ```cmd
   py -3.11 check_setup.py
   ```

3. Run training:
   ```cmd
   py -3.11 mental_health_ai/train.py --model all
   ```

4. Run web app:
   ```cmd
   py -3.11 mental_health_ai/web_app/app.py
   ```

---

**Need help?** Check `INSTALL_PYTHON.md` for detailed Python installation instructions.


