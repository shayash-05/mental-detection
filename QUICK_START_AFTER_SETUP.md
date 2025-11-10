# Quick Start Guide - After Setup

## 🚀 Quick Start (5 Minutes)

After running `install_with_python311.bat` successfully, follow these steps:

### 1. Verify Everything Works (1 minute)

```cmd
py -3.11 check_setup.py
```

**Expected output:** All checks should pass ✅

### 2. Test Your Datasets (1 minute)

```cmd
py -3.11 test_datasets.py
```

**Expected output:** Should show loaded datasets with file counts

### 3. Train a Model (2-10 minutes)

Start with the text model (fastest):

```cmd
py -3.11 mental_health_ai/train.py --model text
```

**Expected output:** Training progress, accuracy metrics, model saved

### 4. Test the System (1 minute)

```cmd
py -3.11 quick_start.py
```

**Expected output:** Sample prediction results

### 5. Start Web App (30 seconds)

```cmd
py -3.11 mental_health_ai/web_app/app.py
```

Then open browser: **http://localhost:5000**

## 🎯 What Each Step Does

### Step 1: Verify Setup
- Checks Python version
- Verifies all dependencies are installed
- Confirms datasets are accessible
- Validates project structure

### Step 2: Test Datasets
- Loads text data from `archive (2)`
- Loads audio data from `archive (3)`
- Loads image data from `archive (4)`
- Shows sample data from each

### Step 3: Train Models
- **Text Model**: Analyzes text for mental health indicators
- **Audio Model**: Analyzes voice tone and stress (takes longer)
- **Image Model**: Analyzes facial expressions (takes longest)

### Step 4: Test System
- Loads trained models
- Runs sample prediction
- Shows results and explanations

### Step 5: Web Interface
- User-friendly dashboard
- Upload text, audio, or images
- Get real-time predictions
- View explanations and resources

## 📋 Complete Command List

```cmd
# Always use: py -3.11 (instead of python)

# 1. Verify setup
py -3.11 check_setup.py

# 2. Test datasets
py -3.11 test_datasets.py

# 3. Train all models (takes time)
py -3.11 mental_health_ai/train.py --model all

# Or train individually:
py -3.11 mental_health_ai/train.py --model text
py -3.11 mental_health_ai/train.py --model audio
py -3.11 mental_health_ai/train.py --model image

# 4. Test the system
py -3.11 quick_start.py

# 5. Start web app
py -3.11 mental_health_ai/web_app/app.py

# 6. Check dataset info
py -3.11 -m mental_health_ai.utils.dataset_info
```

## ⚠️ Important Reminders

1. **Always use `py -3.11`** instead of `python`
2. **Train models first** before using web app
3. **Start with text model** - it's the fastest
4. **Be patient** - training can take time
5. **Check datasets** - make sure all archives are extracted

## 🆘 Common Issues

### Issue: "Models not found"
**Solution:** Train models first:
```cmd
py -3.11 mental_health_ai/train.py --model text
```

### Issue: "Dataset not found"
**Solution:** Make sure archives are extracted:
- `archive (2)/` - Text data
- `archive (3)/` - Audio data
- `archive (4)/` - Image data

### Issue: "Out of memory"
**Solution:** Train models one at a time:
```cmd
py -3.11 mental_health_ai/train.py --model text
# Wait for completion, then:
py -3.11 mental_health_ai/train.py --model audio
```

## 📚 More Information

- **Detailed guide:** `AFTER_SETUP.md`
- **Quick reference:** `NEXT_STEPS.txt`
- **Project overview:** `README.md`
- **Setup help:** `SETUP_GUIDE.md`

## ✅ Success Checklist

- [ ] Setup verified (`py -3.11 check_setup.py`)
- [ ] Datasets tested (`py -3.11 test_datasets.py`)
- [ ] Models trained (`py -3.11 mental_health_ai/train.py --model all`)
- [ ] System tested (`py -3.11 quick_start.py`)
- [ ] Web app running (`py -3.11 mental_health_ai/web_app/app.py`)

---

**Ready?** Start with: `py -3.11 check_setup.py`

