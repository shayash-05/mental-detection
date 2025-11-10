"""
Data Loader Utility
Loads and prepares data from existing datasets
"""

import os
import sys
import json
import glob
from typing import List, Tuple

# Add parent directory to path
sys.path.append(os.path.dirname(os.path.dirname(os.path.dirname(__file__))))

try:
    from mental_health_ai.config import BASE_DIR
except ImportError:
    import os
    BASE_DIR = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(__file__))))

class DataLoader:
    """Utility class for loading datasets"""
    
    def __init__(self):
        self.base_dir = BASE_DIR
    
    def load_audio_data(self, archive_path: str = None) -> List[Tuple[str, str]]:
        """
        Load audio files from archive folder
        
        Returns:
            List of tuples (audio_path, label)
        """
        if archive_path is None:
            archive_path = os.path.join(self.base_dir, "archive (3)")
        
        audio_files = []
        
        if not os.path.exists(archive_path):
            print(f"Audio archive not found at {archive_path}")
            return audio_files
        
        # Check for consolidated audio folder first (has nested Actor subdirectories)
        consolidated_folder = os.path.join(archive_path, "audio_speech_actors_01-24")
        if os.path.exists(consolidated_folder):
            print(f"Loading audio files from consolidated folder: {consolidated_folder}")
            # Search recursively for all WAV files in subdirectories
            wav_files = glob.glob(os.path.join(consolidated_folder, "**", "*.wav"), recursive=True)
            for wav_file in wav_files:
                filename = os.path.basename(wav_file)
                parts = filename.split('-')
                # Format: 03-01-01-01-01-01-01.wav
                # Modality-VocalChannel-Emotion-Intensity-Statement-Repetition-Actor
                emotion_code = parts[2] if len(parts) > 2 else "01"
                label = self._map_emotion_code(emotion_code)
                audio_files.append((wav_file, label))
            print(f"Loaded {len(audio_files)} audio files from consolidated folder")
        
        # Also check individual actor directories
        for actor_dir in glob.glob(os.path.join(archive_path, "Actor_*")):
            actor_name = os.path.basename(actor_dir)
            
            # Get all wav files
            wav_files = glob.glob(os.path.join(actor_dir, "*.wav"))
            
            for wav_file in wav_files:
                # Extract emotion from filename (format: 03-01-01-01-01-01-01.wav)
                # Format: Modality-VocalChannel-Emotion-Intensity-Statement-Repetition-Actor
                filename = os.path.basename(wav_file)
                parts = filename.split('-')
                
                # Map emotion codes to labels
                emotion_code = parts[2] if len(parts) > 2 else "01"
                label = self._map_emotion_code(emotion_code)
                
                # Avoid duplicates if file already loaded from consolidated folder
                if (wav_file, label) not in audio_files:
                    audio_files.append((wav_file, label))
        
        print(f"Total audio files loaded: {len(audio_files)}")
        return audio_files
    
    def load_image_data(self, archive_path: str = None) -> List[Tuple[str, str]]:
        """
        Load image files from archive folder
        
        Returns:
            List of tuples (image_path, label)
        """
        if archive_path is None:
            archive_path = os.path.join(self.base_dir, "archive (4)")
        
        image_files = []
        
        if not os.path.exists(archive_path):
            print(f"Image archive not found at {archive_path}")
            return image_files
        
        # Load from train and test directories
        for split in ["train", "test"]:
            split_path = os.path.join(archive_path, split)
            if not os.path.exists(split_path):
                continue
            
            # Get all jpg files
            jpg_files = glob.glob(os.path.join(split_path, "**", "*.jpg"), recursive=True)
            
            for jpg_file in jpg_files:
                # Try to infer label from directory structure or filename
                # Adjust based on your dataset structure
                label = self._infer_image_label(jpg_file)
                image_files.append((jpg_file, label))
        
        return image_files
    
    def _map_emotion_code(self, code: str) -> str:
        """Map emotion code to mental health label"""
        # Based on RAVDESS dataset structure:
        # 03-01-01-01-01-01-01.wav format: Modality-VocalChannel-Emotion-Intensity-Statement-Repetition-Actor
        # Emotion codes: 01=Neutral, 02=Calm, 03=Happy, 04=Sad, 05=Angry, 06=Fearful, 07=Disgust, 08=Surprised
        emotion_mapping = {
            "01": "normal",      # Neutral
            "02": "normal",      # Calm
            "03": "normal",      # Happy
            "04": "depression",  # Sad
            "05": "stress",      # Angry
            "06": "anxiety",     # Fearful
            "07": "stress",      # Disgust
            "08": "anxiety"      # Surprised
        }
        return emotion_mapping.get(code, "normal")
    
    def _infer_image_label(self, image_path: str) -> str:
        """Infer label from image path"""
        path_lower = image_path.lower()
        
        # Check for keywords in path
        if "depression" in path_lower or "sad" in path_lower:
            return "depression"
        elif "anxiety" in path_lower or "worried" in path_lower or "fear" in path_lower:
            return "anxiety"
        elif "stress" in path_lower or "stressed" in path_lower:
            return "stress"
        elif "happy" in path_lower or "normal" in path_lower or "neutral" in path_lower:
            return "normal"
        else:
            # Default to normal if can't determine
            return "normal"
    
    def load_text_data(self, csv_path: str = None, json_path: str = None) -> List[Tuple[str, str]]:
        """
        Load text data from CSV or JSON file
        
        Args:
            csv_path: Path to CSV file (optional, will check archive (2) if None)
            json_path: Path to JSON file (optional)
        
        Returns:
            List of tuples (text, label)
        """
        text_data = []
        
        # First, try to load from CSV in archive (2)
        if csv_path is None:
            csv_path = os.path.join(self.base_dir, "archive (2)", "data_to_be_cleansed.csv")
        
        if os.path.exists(csv_path):
            print(f"Loading text data from CSV: {csv_path}")
            import pandas as pd
            try:
                df = pd.read_csv(csv_path, encoding='utf-8', on_bad_lines='skip')
                
                # Check for common column names
                text_col = None
                label_col = None
                
                # Try to find text column
                for col in ['text', 'Text', 'TEXT', 'content', 'Content', 'post', 'Post']:
                    if col in df.columns:
                        text_col = col
                        break
                
                # Try to find label column
                for col in ['target', 'Target', 'TARGET', 'label', 'Label', 'LABEL', 'depression', 'Depression']:
                    if col in df.columns:
                        label_col = col
                        break
                
                if text_col:
                    for idx, row in df.iterrows():
                        text = str(row[text_col])
                        
                        # Skip empty or very short texts
                        if len(text.strip()) < 10:
                            continue
                        
                        # Determine label
                        if label_col and label_col in df.columns:
                            target = row[label_col]
                            # Map target: 1 = depression, 0 = normal
                            label = "depression" if int(target) == 1 else "normal"
                        else:
                            # Default to depression if no label column (since it's from depression subreddit)
                            label = "depression"
                        
                        text_data.append((text, label))
                    
                    print(f"Loaded {len(text_data)} text samples from CSV")
                    return text_data
                else:
                    print(f"Could not find text column in CSV. Available columns: {df.columns.tolist()}")
            except Exception as e:
                print(f"Error loading CSV: {str(e)}")
        
        # Fallback to JSON
        if json_path is None:
            json_path = os.path.join(self.base_dir, "mental_health_ai", "data", "text", "sample_text_data.json")
        
        if os.path.exists(json_path):
            print(f"Loading text data from JSON: {json_path}")
            with open(json_path, 'r', encoding='utf-8') as f:
                data = json.load(f)
            
            for item in data:
                text_data.append((item['text'], item['label']))
            
            print(f"Loaded {len(text_data)} text samples from JSON")
            return text_data
        
        print("No text data found. Please check archive (2) folder or create sample data.")
        return text_data

