"""
Audio Data Collector for Mental Health Analysis
Processes audio files for voice tone and stress analysis
"""

import os
import sys
import librosa
import numpy as np
import json
from typing import List, Dict
from datetime import datetime

# Add parent directory to path
sys.path.append(os.path.dirname(os.path.dirname(os.path.dirname(__file__))))

from mental_health_ai.config import AUDIO_DATA_DIR, AUDIO_SAMPLE_RATE, AUDIO_DURATION

class AudioDataCollector:
    """Collects and processes audio data for mental health analysis"""
    
    def __init__(self):
        self.audio_data_dir = AUDIO_DATA_DIR
        self.sample_rate = AUDIO_SAMPLE_RATE
        self.duration = AUDIO_DURATION
        os.makedirs(self.audio_data_dir, exist_ok=True)
    
    def process_audio_file(self, audio_path: str, label: str = "unknown"):
        """
        Process a single audio file and extract features
        
        Args:
            audio_path: Path to audio file
            label: Label for the audio (depression, anxiety, stress, normal)
        """
        try:
            # Load audio file
            y, sr = librosa.load(audio_path, sr=self.sample_rate, duration=self.duration)
            
            # Extract features
            features = self.extract_features(y, sr)
            
            return {
                "file_path": audio_path,
                "label": label,
                "features": features,
                "duration": len(y) / sr,
                "sample_rate": sr,
                "timestamp": datetime.now().isoformat()
            }
        except Exception as e:
            print(f"Error processing audio file {audio_path}: {str(e)}")
            return None
    
    def extract_features(self, y: np.ndarray, sr: int) -> Dict:
        """
        Extract audio features for mental health analysis
        
        Args:
            y: Audio time series
            sr: Sample rate
        """
        features = {}
        
        # Basic features
        features["duration"] = len(y) / sr
        features["mean_amplitude"] = np.mean(np.abs(y))
        features["std_amplitude"] = np.std(y)
        
        # Spectral features
        spectral_centroids = librosa.feature.spectral_centroid(y=y, sr=sr)[0]
        features["spectral_centroid_mean"] = np.mean(spectral_centroids)
        features["spectral_centroid_std"] = np.std(spectral_centroids)
        
        # Zero crossing rate (voice activity)
        zcr = librosa.feature.zero_crossing_rate(y)[0]
        features["zcr_mean"] = np.mean(zcr)
        features["zcr_std"] = np.std(zcr)
        
        # MFCC features (Mel-frequency cepstral coefficients)
        mfccs = librosa.feature.mfcc(y=y, sr=sr, n_mfcc=13)
        for i in range(13):
            features[f"mfcc_{i}_mean"] = np.mean(mfccs[i])
            features[f"mfcc_{i}_std"] = np.std(mfccs[i])
        
        # Chroma features (pitch class)
        chroma = librosa.feature.chroma_stft(y=y, sr=sr)
        features["chroma_mean"] = np.mean(chroma)
        features["chroma_std"] = np.std(chroma)
        
        # Tempo (speech rate)
        tempo, _ = librosa.beat.beat_track(y=y, sr=sr)
        features["tempo"] = tempo
        
        # Tonnetz (harmonic network)
        tonnetz = librosa.feature.tonnetz(y=librosa.effects.harmonic(y), sr=sr)
        features["tonnetz_mean"] = np.mean(tonnetz)
        
        return features
    
    def process_directory(self, directory_path: str, label_mapping: Dict[str, str] = None):
        """
        Process all audio files in a directory
        
        Args:
            directory_path: Path to directory containing audio files
            label_mapping: Dictionary mapping file patterns to labels
        """
        audio_files = []
        
        # Walk through directory
        for root, dirs, files in os.walk(directory_path):
            for file in files:
                if file.endswith(('.wav', '.mp3', '.flac', '.m4a')):
                    audio_path = os.path.join(root, file)
                    
                    # Determine label from file path or mapping
                    label = "unknown"
                    if label_mapping:
                        for pattern, lbl in label_mapping.items():
                            if pattern in audio_path.lower():
                                label = lbl
                                break
                    else:
                        # Try to infer from directory structure
                        if "depression" in audio_path.lower():
                            label = "depression"
                        elif "anxiety" in audio_path.lower():
                            label = "anxiety"
                        elif "stress" in audio_path.lower():
                            label = "stress"
                        elif "normal" in audio_path.lower() or "neutral" in audio_path.lower():
                            label = "normal"
                    
                    # Process audio file
                    audio_data = self.process_audio_file(audio_path, label)
                    if audio_data:
                        audio_files.append(audio_data)
        
        # Save processed data
        output_path = os.path.join(self.audio_data_dir, "processed_audio_data.json")
        with open(output_path, "w", encoding="utf-8") as f:
            json.dump(audio_files, f, indent=2, ensure_ascii=False)
        
        return audio_files

if __name__ == "__main__":
    import sys
    sys.path.append(os.path.dirname(os.path.dirname(os.path.dirname(__file__))))
    from config import BASE_DIR
    
    collector = AudioDataCollector()
    
    # Process existing audio data from archive folder
    archive_path = os.path.join(BASE_DIR, "archive (3)")
    if os.path.exists(archive_path):
        print(f"Processing audio files from {archive_path}...")
        # Process all audio files in the archive
        collector.process_directory(archive_path)
        print("Audio data processing completed!")
    else:
        print(f"Audio data directory not found at {archive_path}. Please check the path.")

