"""
Test script to verify audio feature extraction works correctly
"""

import sys
import os
sys.path.append(os.path.dirname(__file__))

from mental_health_ai.models.audio_model import AudioMentalHealthModel
from mental_health_ai.utils.data_loader import DataLoader

def test_audio_features():
    """Test audio feature extraction"""
    print("=" * 70)
    print("Testing Audio Feature Extraction")
    print("=" * 70)
    print()
    
    # Load audio data
    loader = DataLoader()
    audio_data = loader.load_audio_data()
    
    if not audio_data:
        print("No audio data found!")
        return
    
    print(f"Found {len(audio_data)} audio files")
    print()
    
    # Test feature extraction on a few files
    model = AudioMentalHealthModel()
    
    print("Testing feature extraction on first 5 files...")
    print()
    
    for i, (audio_path, label) in enumerate(audio_data[:5]):
        print(f"File {i+1}: {os.path.basename(audio_path)}")
        print(f"  Label: {label}")
        
        try:
            features = model.extract_features(audio_path)
            if features is not None:
                print(f"  [SUCCESS] Feature shape: {features.shape}")
                print(f"  Feature vector length: {len(features)}")
                print(f"  Feature type: {type(features)}")
                print(f"  Feature dtype: {features.dtype}")
            else:
                print(f"  [FAILED] Failed to extract features")
        except Exception as e:
            print(f"  [ERROR] Error: {str(e)}")
        
        print()
    
    print("=" * 70)
    print("Test Complete")
    print("=" * 70)

if __name__ == "__main__":
    test_audio_features()

