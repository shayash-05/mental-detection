# AI-Driven Early Detection and Intervention System for Mental Health Disorders

## 🧠 Project Overview

This is a comprehensive **multimodal AI system** for early detection and intervention of mental health disorders (depression, anxiety, stress). The system analyzes three types of input:

1. **Text** - Social media posts, journal entries, messages
2. **Audio** - Voice recordings for tone and stress analysis
3. **Image** - Facial expressions for emotion detection

## ✨ Key Features

- **Multimodal Analysis**: Combines text, audio, and image data for comprehensive assessment
- **Early Detection**: Identifies signs of depression, anxiety, and stress
- **Explainable AI**: Provides explanations for predictions to build trust
- **User-Friendly Dashboard**: Web interface for easy interaction
- **Intervention Resources**: Automatic recommendations and help resource links
- **Ethical AI**: Privacy-focused design with transparency

## 📁 Project Structure

```
mental_health_ai/
├── config.py                 # Configuration settings
├── data_collection/          # Data collection scripts
│   ├── text_data_collector.py
│   ├── audio_data_collector.py
│   └── image_data_collector.py
├── models/                   # AI models
│   ├── text_model.py         # NLP model for text analysis
│   ├── audio_model.py        # Audio processing model
│   ├── image_model.py        # Computer vision model
│   └── multimodal_model.py   # Fusion model combining all modalities
├── explainability/           # Explainability module
│   └── explainer.py
├── utils/                    # Utility functions
│   └── data_loader.py
├── web_app/                  # Flask web application
│   ├── app.py
│   └── templates/
│       └── index.html
└── train.py                  # Training script
```

## 🚀 Installation

### Prerequisites

- **Python 3.8-3.12** (Recommended: Python 3.11) - [Download Python](https://www.python.org/downloads/)
  - ⚠️ **Important:** TensorFlow supports Python 3.8-3.12
  - If you have Python 3.13+, see `PYTHON_VERSION_WARNING.md`
- **All three datasets extracted** in project root:
  - `archive (2)/` - Text data (CSV)
  - `archive (3)/` - Audio data (WAV files)
  - `archive (4)/` - Image data (JPG files)

### Quick Setup

**Windows Users:**
1. Install Python from [python.org](https://www.python.org/downloads/)
   - **IMPORTANT:** Check "Add Python to PATH" during installation
2. Run setup script: `setup_windows.bat`
3. Or follow: `QUICK_START_WINDOWS.md`

**All Platforms:**
1. **Install dependencies**:
```bash
pip install -r requirements.txt
```

2. **Verify setup**:
```bash
python check_setup.py
```

3. **Set up environment variables** (optional, for Twitter API):
```bash
# Windows
set TWITTER_API_KEY=your_key
set TWITTER_API_SECRET=your_secret

# Linux/Mac
export TWITTER_API_KEY="your_key"
export TWITTER_API_SECRET="your_secret"
```

### Troubleshooting

- **Python not found?** See `INSTALL_PYTHON.md`
- **Python 3.14/3.13 compatibility issues?** See `PYTHON_VERSION_WARNING.md`
- **TensorFlow installation fails?** Use Python 3.11 or 3.12, or run `install_with_python311.bat`
- **Setup issues?** See `SETUP_GUIDE.md`
- **Windows specific?** See `QUICK_START_WINDOWS.md`

## 📊 Dataset Setup

The project uses datasets from the `archive` folders:

- **Audio Data**: `archive (3)/` - Contains WAV files organized by actors
- **Image Data**: `archive (4)/` - Contains JPG files in train/test folders
- **Text Data**: Will be created automatically or can be collected from social media

## 🎯 Usage

### 1. Prepare Data

Process existing datasets:

```bash
# Process audio data
python -m mental_health_ai.data_collection.audio_data_collector

# Process image data
python -m mental_health_ai.data_collection.image_data_collector

# Create sample text data
python -m mental_health_ai.data_collection.text_data_collector
```

### 2. Train Models

Train individual models or all at once:

```bash
# Train all models
python mental_health_ai/train.py --model all

# Train specific model
python mental_health_ai/train.py --model text
python mental_health_ai/train.py --model audio
python mental_health_ai/train.py --model image
```

### 3. Run Web Application

Start the Flask web server:

```bash
python mental_health_ai/web_app/app.py
```

Then open your browser and navigate to: `http://localhost:5000`

### 4. Use the System

1. Enter text in the text area (optional)
2. Upload an audio file (optional)
3. Upload an image file (optional)
4. Click "Analyze Mental Health"
5. View predictions, explanations, and resource recommendations

## 🔬 Model Details

### Text Model
- **Architecture**: Bidirectional LSTM with attention
- **Features**: Word embeddings, sentiment analysis
- **Input**: Text sequences (max 512 tokens)

### Audio Model
- **Architecture**: CNN or Dense network
- **Features**: MFCC, spectral centroid, zero-crossing rate, chroma
- **Input**: Audio files (5 seconds, 22kHz sample rate)

### Image Model
- **Architecture**: Transfer learning (VGG16/ResNet50) or custom CNN
- **Features**: Facial expression patterns
- **Input**: Images (224x224 pixels)

### Multimodal Fusion
- **Method**: Weighted averaging or learned fusion network
- **Combines**: Predictions from all three modalities

## 📈 Explainability

The system provides explanations for predictions:

- **Text**: Highlights important words/phrases
- **Audio**: Explains voice characteristics (pitch, tone, energy)
- **Image**: Describes facial expression patterns
- **Multimodal**: Shows contribution from each modality

## 🎨 Features

### Dashboard Features
- Modern, responsive UI
- Real-time analysis
- Visual score bars
- Alert system for high-risk predictions
- Resource links for help

### Intervention System
- Automatic alerts when thresholds are exceeded
- Personalized resource recommendations
- Links to mental health organizations
- Crisis hotline information

## ⚠️ Important Notes

1. **This is a research/educational project** - Not a replacement for professional medical advice
2. **Privacy**: All uploaded files are processed and deleted immediately
3. **Ethical Use**: Use responsibly and with user consent
4. **Data Quality**: Model performance depends on training data quality

## 🔒 Privacy & Ethics

- No data is stored permanently
- All uploads are deleted after processing
- User privacy is prioritized
- Transparent AI explanations
- Fair and unbiased predictions

## 📝 Future Enhancements

- [ ] Real-time voice analysis
- [ ] Mobile app version
- [ ] Integration with healthcare systems
- [ ] Advanced explainability (LIME, SHAP)
- [ ] Multi-language support
- [ ] Longitudinal tracking
- [ ] Professional dashboard for clinicians

## 🤝 Contributing

This is an educational project. Contributions and improvements are welcome!

## 📄 License

This project is for educational purposes. Please use responsibly and ethically.

## 🙏 Acknowledgments

- Open-source datasets used for training
- Mental health organizations for resource links
- AI/ML community for tools and frameworks

## 📧 Support

For questions or issues, please refer to the project documentation or create an issue.

---

**Remember**: This tool is for early detection and awareness. Always consult with mental health professionals for diagnosis and treatment.

"# mental-detection" 
