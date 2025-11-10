# Dataset Information

## Available Datasets

This project uses three main datasets:

### 📝 Archive (2) - Text Data
- **Format**: CSV file (`data_to_be_cleansed.csv`)
- **Source**: Reddit r/depression posts
- **Columns**: 
  - `text`: Post content
  - `title`: Post title
  - `target`: Label (1 = depression, 0 = normal)
- **Size**: ~29,000+ rows
- **Usage**: Training text model for depression detection

### 🎤 Archive (3) - Audio Data
- **Format**: WAV audio files
- **Source**: RAVDESS (Ryerson Audio-Visual Database of Emotional Speech and Song)
- **Structure**: 
  - Organized by actors (Actor_01 to Actor_24)
  - Filename format: `03-01-01-01-01-01-01.wav`
    - Format: Modality-VocalChannel-Emotion-Intensity-Statement-Repetition-Actor
    - Emotion codes: 01=Neutral, 02=Calm, 03=Happy, 04=Sad, 05=Angry, 06=Fearful, 07=Disgust, 08=Surprised
- **Size**: ~1,440 audio files
- **Usage**: Training audio model for voice tone and stress analysis

### 📷 Archive (4) - Image Data
- **Format**: JPG image files
- **Structure**: 
  - `train/` folder: Training images
  - `test/` folder: Test images
- **Size**: ~35,000+ images
- **Usage**: Training image model for facial expression analysis

## Data Mapping

### Audio Emotion to Mental Health Labels
- **Neutral (01)** → `normal`
- **Calm (02)** → `normal`
- **Happy (03)** → `normal`
- **Sad (04)** → `depression`
- **Angry (05)** → `stress`
- **Fearful (06)** → `anxiety`
- **Disgust (07)** → `stress`
- **Surprised (08)** → `anxiety`

### Text Labels
- **target = 1** → `depression`
- **target = 0** → `normal`

## Checking Dataset Status

Run the dataset info script to see what's available:

```bash
python -m mental_health_ai.utils.dataset_info
```

This will show:
- Which datasets are available
- File counts
- Dataset structure
- Column information (for CSV)

## Data Processing

The system automatically processes these datasets:

1. **Text Data**: Loads from CSV, maps labels, saves to JSON
2. **Audio Data**: Extracts features (MFCC, spectral, etc.) from WAV files
3. **Image Data**: Processes images, detects faces, extracts features

## Notes

- All datasets should be extracted from their zip files
- The system looks for datasets in the project root directory
- Paths can be customized in `mental_health_ai/config.py`
- Data is processed on-the-fly during training

