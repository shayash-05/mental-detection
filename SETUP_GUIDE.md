# Setup Guide - Mental Health AI System

## Prerequisites

### 1. Python Installation

Make sure Python is installed on your system:

**Windows:**
- Download Python from [python.org](https://www.python.org/downloads/)
- During installation, check "Add Python to PATH"
- Verify installation: Open Command Prompt and run:
  ```cmd
  python --version
  ```
  You should see something like `Python 3.8.x` or higher

**If Python is not found:**
- Make sure Python is added to PATH
- Try using `py` instead of `python`:
  ```cmd
  py --version
  ```

### 2. Extract Dataset Archives

Make sure all three dataset archives are extracted in the project root:

```
C:\AI  PROJECT\
├── archive (2)\
│   └── data_to_be_cleansed.csv
├── archive (3)\
│   ├── Actor_01\
│   ├── Actor_02\
│   ├── ...
│   └── audio_speech_actors_01-24\
│       ├── Actor_01\
│       ├── Actor_02\
│       └── ...
└── archive (4)\
    ├── train\
    └── test\
```

## Installation Steps

### Step 1: Navigate to Project Directory

```cmd
cd "C:\AI  PROJECT"
```

### Step 2: Create Virtual Environment (Recommended)

```cmd
python -m venv venv
```

Activate virtual environment:

**Windows:**
```cmd
venv\Scripts\activate
```

### Step 3: Install Dependencies

```cmd
pip install -r requirements.txt
```

**Note:** If you get errors, try upgrading pip first:
```cmd
python -m pip install --upgrade pip
```

### Step 4: Verify Dataset Access

Test if all datasets are accessible:

```cmd
python test_datasets.py
```

Or check dataset info:

```cmd
python -m mental_health_ai.utils.dataset_info
```

## Common Issues and Solutions

### Issue 1: Python Not Found

**Solution:**
- Install Python from [python.org](https://www.python.org/downloads/)
- Make sure to check "Add Python to PATH" during installation
- Restart Command Prompt after installation

### Issue 2: pip Not Found

**Solution:**
```cmd
python -m ensurepip --upgrade
```

### Issue 3: Module Not Found Errors

**Solution:**
- Make sure you're in the project root directory
- Activate virtual environment if using one
- Install dependencies: `pip install -r requirements.txt`

### Issue 4: TensorFlow Installation Issues

**Solution:**
- Make sure you have Python 3.8-3.11 (TensorFlow 2.10+ requires this)
- For Windows, you might need Visual C++ Redistributable:
  - Download from Microsoft's website
- Try installing TensorFlow separately:
  ```cmd
  pip install tensorflow
  ```

### Issue 5: Audio Processing Errors (librosa)

**Solution:**
- Install soundfile: `pip install soundfile`
- On Windows, you might need to install FFmpeg
- Or use conda: `conda install -c conda-forge librosa`

### Issue 6: Dataset Not Found

**Solution:**
- Make sure archives are extracted (not just zip files)
- Check folder names match exactly: `archive (2)`, `archive (3)`, `archive (4)`
- Verify paths in `mental_health_ai/config.py`

## Quick Start After Installation

### 1. Test Datasets

```cmd
python test_datasets.py
```

### 2. Train Models

```cmd
# Train all models
python mental_health_ai/train.py --model all

# Or train individually
python mental_health_ai/train.py --model text
python mental_health_ai/train.py --model audio
python mental_health_ai/train.py --model image
```

### 3. Run Web Application

```cmd
python mental_health_ai/web_app/app.py
```

Then open browser: `http://localhost:5000`

## Alternative: Using Anaconda

If you prefer using Anaconda:

```cmd
# Create environment
conda create -n mental-health-ai python=3.10

# Activate environment
conda activate mental-health-ai

# Install dependencies
pip install -r requirements.txt

# Or install via conda (some packages)
conda install -c conda-forge numpy pandas scikit-learn matplotlib seaborn
pip install tensorflow librosa opencv-python flask
```

## Verification Checklist

- [ ] Python 3.8+ installed and in PATH
- [ ] All three archives extracted
- [ ] Virtual environment created (optional but recommended)
- [ ] All dependencies installed
- [ ] Datasets accessible (run `test_datasets.py`)
- [ ] Models can be trained (run training script)
- [ ] Web app runs successfully

## Getting Help

If you encounter issues:

1. Check error messages carefully
2. Verify Python version: `python --version`
3. Verify all datasets are extracted
4. Try reinstalling dependencies: `pip install -r requirements.txt --force-reinstall`
5. Check dataset paths in `mental_health_ai/config.py`

## Next Steps

After successful installation:

1. Read `README.md` for project overview
2. Read `DATASET_INFO.md` for dataset details
3. Run `test_datasets.py` to verify everything works
4. Start training models
5. Use the web interface for predictions

