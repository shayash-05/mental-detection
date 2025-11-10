# What to Do After Running install_with_python311.bat

## ✅ After Successful Setup

Once `install_with_python311.bat` completes successfully, follow these steps:

## Step 1: Verify Setup

Check that everything is installed correctly:

```cmd
py -3.11 check_setup.py
```

This will verify:
- ✅ Python version is correct
- ✅ All dependencies are installed
- ✅ All datasets are accessible
- ✅ Project structure is correct

## Step 2: Test Dataset Access

Verify that all three datasets can be loaded:

```cmd
py -3.11 test_datasets.py
```

This will:
- Check if text data from `archive (2)` can be loaded
- Check if audio data from `archive (3)` can be loaded
- Check if image data from `archive (4)` can be loaded
- Show sample data from each dataset

## Step 3: Check Dataset Information

View detailed information about your datasets:

```cmd
py -3.11 -m mental_health_ai.utils.dataset_info
```

This shows:
- How many files are in each dataset
- Dataset structure
- File counts

## Step 4: Process Datasets (Optional)

If you want to process the raw datasets into JSON format:

```cmd
# Process text data from CSV
py -3.11 -m mental_health_ai.data_collection.text_data_collector

# Process audio data
py -3.11 -m mental_health_ai.data_collection.audio_data_collector

# Process image data
py -3.11 -m mental_health_ai.data_collection.image_data_collector
```

**Note:** This step is optional - the training script will process data automatically.

## Step 5: Train Models

### Option A: Train All Models

Train all three models (text, audio, image):

```cmd
py -3.11 mental_health_ai/train.py --model all
```

**Note:** This may take a long time depending on your dataset size and computer speed.

### Option B: Train Models Individually

Train models one at a time:

```cmd
# Train text model
py -3.11 mental_health_ai/train.py --model text

# Train audio model (takes longer)
py -3.11 mental_health_ai/train.py --model audio

# Train image model (takes longest)
py -3.11 mental_health_ai/train.py --model image
```

### Training Tips:

- **Start with text model** - It's the fastest to train
- **Limit dataset size** - The script automatically limits to 10,000 text samples for faster training
- **Monitor progress** - Training shows progress bars and accuracy metrics
- **Be patient** - Audio and image models can take hours depending on dataset size

## Step 6: Test the System

After training, test the system:

```cmd
# Quick test
py -3.11 quick_start.py
```

This will:
- Load the trained models
- Run a sample prediction
- Show example results

## Step 7: Start Web Application

Launch the web interface:

```cmd
py -3.11 mental_health_ai/web_app/app.py
```

Then:
1. Open your web browser
2. Go to: `http://localhost:5000`
3. You'll see the Mental Health AI dashboard

### Using the Web Interface:

1. **Enter Text** - Type or paste text to analyze
2. **Upload Audio** - Upload a voice recording (WAV, MP3)
3. **Upload Image** - Upload a facial image (JPG, PNG)
4. **Click "Analyze Mental Health"** - Get predictions
5. **View Results** - See predictions, explanations, and resource recommendations

## Step 8: Use Python API (Alternative)

Instead of the web interface, you can use the Python API:

```python
from mental_health_ai.models.multimodal_model import MultimodalMentalHealthModel

# Initialize model
model = MultimodalMentalHealthModel()
model.load_models()

# Analyze text
results = model.predict(text="I feel so hopeless and empty inside.")
print(results)

# Get explanation
explanation = model.explain_prediction(text="I feel so hopeless and empty inside.")
print(explanation)
```

## Common Commands Reference

### Always Use `py -3.11` Instead of `python`

```cmd
# Check setup
py -3.11 check_setup.py

# Test datasets
py -3.11 test_datasets.py

# Train models
py -3.11 mental_health_ai/train.py --model all

# Run web app
py -3.11 mental_health_ai/web_app/app.py

# Check dataset info
py -3.11 -m mental_health_ai.utils.dataset_info
```

## Troubleshooting

### Problem: Models not found during training

**Solution:** Make sure you've run the training script first:
```cmd
py -3.11 mental_health_ai/train.py --model text
```

### Problem: Web app can't load models

**Solution:** Train the models first, then start the web app:
```cmd
py -3.11 mental_health_ai/train.py --model all
py -3.11 mental_health_ai/web_app/app.py
```

### Problem: Out of memory during training

**Solution:** 
- Reduce batch size in `mental_health_ai/config.py`
- Train models one at a time
- Limit dataset size (already done for text model)

### Problem: Datasets not found

**Solution:**
- Make sure all three archives are extracted
- Check folder names: `archive (2)`, `archive (3)`, `archive (4)`
- Verify they're in the project root directory

## Next Steps

1. ✅ **Verify setup** - `py -3.11 check_setup.py`
2. ✅ **Test datasets** - `py -3.11 test_datasets.py`
3. ✅ **Train models** - `py -3.11 mental_health_ai/train.py --model all`
4. ✅ **Start web app** - `py -3.11 mental_health_ai/web_app/app.py`
5. ✅ **Use the system** - Analyze mental health from text, audio, and images

## Important Notes

- **Always use `py -3.11`** instead of `python` for this project
- **Train models first** before using the web app
- **Be patient** - Training can take time
- **Start with text model** - It's the fastest to train and test

## Getting Help

If you encounter issues:

1. Check error messages carefully
2. Run `py -3.11 check_setup.py` to verify setup
3. See `README.md` for project overview
4. See `SETUP_GUIDE.md` for detailed setup instructions
5. See `FIX_PYTHON314.md` if you have Python version issues

---

**Ready to start?** Run: `py -3.11 check_setup.py`

