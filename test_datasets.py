"""
Test script to verify all datasets are accessible
"""

import os
import sys

sys.path.append(os.path.dirname(__file__))

from mental_health_ai.utils.data_loader import DataLoader
from mental_health_ai.utils.dataset_info import DatasetInfo

def test_datasets():
    """Test loading all datasets"""
    print("=" * 70)
    print("TESTING DATASET ACCESS")
    print("=" * 70)
    print()
    
    # Show dataset info
    info = DatasetInfo()
    info.print_dataset_summary()
    
    print()
    print("=" * 70)
    print("TESTING DATA LOADERS")
    print("=" * 70)
    print()
    
    loader = DataLoader()
    
    # Test text data
    print("📝 Testing Text Data Loader...")
    try:
        text_data = loader.load_text_data()
        print(f"   ✅ Loaded {len(text_data)} text samples")
        if text_data:
            print(f"   Sample: {text_data[0][0][:50]}...")
            print(f"   Label: {text_data[0][1]}")
    except Exception as e:
        print(f"   ❌ Error: {str(e)}")
    print()
    
    # Test audio data
    print("🎤 Testing Audio Data Loader...")
    try:
        audio_data = loader.load_audio_data()
        print(f"   ✅ Loaded {len(audio_data)} audio files")
        if audio_data:
            print(f"   Sample: {os.path.basename(audio_data[0][0])}")
            print(f"   Label: {audio_data[0][1]}")
    except Exception as e:
        print(f"   ❌ Error: {str(e)}")
    print()
    
    # Test image data
    print("📷 Testing Image Data Loader...")
    try:
        image_data = loader.load_image_data()
        print(f"   ✅ Loaded {len(image_data)} image files")
        if image_data:
            print(f"   Sample: {os.path.basename(image_data[0][0])}")
            print(f"   Label: {image_data[0][1]}")
    except Exception as e:
        print(f"   ❌ Error: {str(e)}")
    print()
    
    print("=" * 70)
    print("TEST COMPLETE")
    print("=" * 70)

if __name__ == "__main__":
    test_datasets()

