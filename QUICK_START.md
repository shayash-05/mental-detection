# Quick Start Guide

## 🚀 Getting Started in 3 Steps

### Step 1: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 2: Prepare Your Data

The system will automatically use datasets from:
- `archive (3)/` - Audio files (WAV format)
- `archive (4)/` - Image files (JPG format)

To process the data:

```bash
# Process audio data
python -m mental_health_ai.data_collection.audio_data_collector

# Process image data  
python -m mental_health_ai.data_collection.image_data_collector

# Create sample text data
python -m mental_health_ai.data_collection.text_data_collector
```

### Step 3: Train Models

Train all models:

```bash
python mental_health_ai/train.py --model all
```

Or train individually:

```bash
# Text model only
python mental_health_ai/train.py --model text

# Audio model only
python mental_health_ai/train.py --model audio

# Image model only
python mental_health_ai/train.py --model image
```

### Step 4: Run the Web Application

```bash
python mental_health_ai/web_app/app.py
```

Then open your browser: **http://localhost:5000**

## 📝 Example Usage

### Using Python API

```python
from mental_health_ai.models.multimodal_model import MultimodalMentalHealthModel

# Initialize model
model = MultimodalMentalHealthModel()
model.load_models()

# Analyze text
results = model.predict(text="I feel so hopeless and empty inside.")
print(results)

# Analyze with all modalities
results = model.predict(
    text="I can't stop worrying about everything.",
    audio_path="path/to/audio.wav",
    image_path="path/to/image.jpg"
)

# Get explanation
explanation = model.explain_prediction(text="...")
print(explanation)
```

### Using Web Interface

1. Open http://localhost:5000
2. Enter text, upload audio, or upload image
3. Click "Analyze Mental Health"
4. View predictions, explanations, and resource recommendations

## 🎯 What Each Model Does

- **Text Model**: Analyzes written text for sentiment and mental health indicators
- **Audio Model**: Analyzes voice tone, pitch, and stress patterns
- **Image Model**: Analyzes facial expressions for emotional states
- **Multimodal Model**: Combines all three for comprehensive analysis

## ⚠️ Important Notes

- Models need to be trained before use
- Training may take time depending on dataset size
- For production use, ensure proper data privacy measures
- This is for educational/research purposes - not a replacement for professional medical advice

## 🆘 Troubleshooting

**Import errors?**
- Make sure you're in the project root directory
- Check that all dependencies are installed: `pip install -r requirements.txt`

**Models not found?**
- Train models first: `python mental_health_ai/train.py --model all`

**Data not found?**
- Ensure `archive (3)` and `archive (4)` folders exist in the project root
- Or update paths in `mental_health_ai/utils/data_loader.py`

**Out of memory?**
- Reduce batch size in `mental_health_ai/config.py`
- Limit dataset size in training script

## 📚 More Information

See `README.md` for detailed documentation.

