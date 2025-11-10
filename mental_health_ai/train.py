"""
Training Script for Mental Health AI Models
Trains text, audio, image, and multimodal models
"""

import os
import sys
import argparse
import numpy as np

# Add parent directory to path
sys.path.append(os.path.dirname(os.path.dirname(__file__)))

from mental_health_ai.models.text_model import TextMentalHealthModel
from mental_health_ai.models.audio_model import AudioMentalHealthModel
from mental_health_ai.models.image_model import ImageMentalHealthModel
from mental_health_ai.utils.data_loader import DataLoader
from mental_health_ai.data_collection.text_data_collector import TextDataCollector

def train_text_model():
    """Train text model"""
    print("=" * 50)
    print("Training Text Model")
    print("=" * 50)
    
    # Load data from archive (2) CSV or other sources
    loader = DataLoader()
    text_data = loader.load_text_data()
    
    # If no data found, try to process CSV from archive (2)
    if not text_data:
        print("No processed text data found. Processing CSV from archive (2)...")
        collector = TextDataCollector()
        
        csv_path = os.path.join(loader.base_dir, "archive (2)", "data_to_be_cleansed.csv")
        if os.path.exists(csv_path):
            print(f"Processing CSV: {csv_path}")
            collector.collect_from_csv(csv_path)
            # Reload data
            text_data = loader.load_text_data()
        
        # If still no data, create sample dataset
        if not text_data:
            print("Creating sample dataset...")
            collector.create_sample_dataset()
            text_data = loader.load_text_data()
    
    if not text_data:
        print("ERROR: No text data available for training!")
        return None
    
    texts, labels = zip(*text_data)
    
    # Limit data size for faster training (optional - remove if you want to use all data)
    max_samples = 10000
    if len(texts) > max_samples:
        print(f"Limiting to {max_samples} samples for faster training...")
        texts = list(texts)[:max_samples]
        labels = list(labels)[:max_samples]
    
    # Train model
    model = TextMentalHealthModel()
    print(f"Training on {len(texts)} text samples...")
    print(f"Label distribution: {dict(zip(*np.unique(labels, return_counts=True)))}")
    history = model.train(list(texts), list(labels))
    
    print("Text model training completed!")
    return model

def train_audio_model():
    """Train audio model"""
    print("=" * 50)
    print("Training Audio Model")
    print("=" * 50)
    
    # Load data
    loader = DataLoader()
    audio_data = loader.load_audio_data()
    
    if not audio_data:
        print("No audio data found in archive (3) folder.")
        return None
    
    audio_paths, labels = zip(*audio_data)
    
    # Limit data for faster training (optional)
    if len(audio_paths) > 1000:
        print(f"Limiting to 1000 samples for faster training...")
        audio_paths = audio_paths[:1000]
        labels = labels[:1000]
    
    # Train model
    model = AudioMentalHealthModel()
    print(f"Training on {len(audio_paths)} audio samples...")
    history = model.train(list(audio_paths), list(labels), use_cnn=False)
    
    print("Audio model training completed!")
    return model

def train_image_model():
    """Train image model"""
    print("=" * 50)
    print("Training Image Model")
    print("=" * 50)
    
    # Load data
    loader = DataLoader()
    image_data = loader.load_image_data()
    
    if not image_data:
        print("No image data found in archive (4) folder.")
        return None
    
    image_paths, labels = zip(*image_data)
    
    # Limit data for faster training (optional)
    if len(image_paths) > 5000:
        print(f"Limiting to 5000 samples for faster training...")
        image_paths = image_paths[:5000]
        labels = labels[:5000]
    
    # Train model
    model = ImageMentalHealthModel(use_transfer_learning=True)
    print(f"Training on {len(image_paths)} image samples...")
    history = model.train(list(image_paths), list(labels))
    
    print("Image model training completed!")
    return model

def main():
    parser = argparse.ArgumentParser(description='Train Mental Health AI Models')
    parser.add_argument('--model', type=str, choices=['text', 'audio', 'image', 'all'],
                       default='all', help='Which model to train')
    parser.add_argument('--skip-existing', action='store_true',
                       help='Skip training if model already exists')
    
    args = parser.parse_args()
    
    if args.model == 'text' or args.model == 'all':
        try:
            train_text_model()
        except Exception as e:
            print(f"Error training text model: {str(e)}")
    
    if args.model == 'audio' or args.model == 'all':
        try:
            train_audio_model()
        except Exception as e:
            print(f"Error training audio model: {str(e)}")
    
    if args.model == 'image' or args.model == 'all':
        try:
            train_image_model()
        except Exception as e:
            print(f"Error training image model: {str(e)}")
    
    print("\n" + "=" * 50)
    print("Training Complete!")
    print("=" * 50)

if __name__ == '__main__':
    main()

