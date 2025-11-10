"""
Dataset Information and Statistics
Provides information about available datasets
"""

import os
import glob
import pandas as pd
from typing import Dict, List
from mental_health_ai.config import BASE_DIR

class DatasetInfo:
    """Provides information about available datasets"""
    
    def __init__(self):
        self.base_dir = BASE_DIR
    
    def get_archive_info(self) -> Dict:
        """Get information about all archive folders"""
        info = {
            "archive_2": {
                "path": os.path.join(self.base_dir, "archive (2)"),
                "type": "text",
                "format": "CSV",
                "description": "Reddit depression posts (text data)"
            },
            "archive_3": {
                "path": os.path.join(self.base_dir, "archive (3)"),
                "type": "audio",
                "format": "WAV",
                "description": "RAVDESS audio speech dataset (voice recordings)"
            },
            "archive_4": {
                "path": os.path.join(self.base_dir, "archive (4)"),
                "type": "image",
                "format": "JPG",
                "description": "Facial expression images"
            }
        }
        
        # Check which archives exist
        for key, data in info.items():
            data["exists"] = os.path.exists(data["path"])
            if data["exists"]:
                if key == "archive_2":
                    csv_file = os.path.join(data["path"], "data_to_be_cleansed.csv")
                    if os.path.exists(csv_file):
                        try:
                            df = pd.read_csv(csv_file, nrows=1)
                            data["columns"] = df.columns.tolist()
                            # Count total rows (approximate)
                            with open(csv_file, 'r', encoding='utf-8') as f:
                                data["approx_rows"] = sum(1 for line in f) - 1  # Subtract header
                        except:
                            data["approx_rows"] = "Unknown"
                
                elif key == "archive_3":
                    # Count audio files
                    wav_files = glob.glob(os.path.join(data["path"], "**", "*.wav"), recursive=True)
                    data["file_count"] = len(wav_files)
                    # Count actors
                    actor_dirs = glob.glob(os.path.join(data["path"], "Actor_*"))
                    data["actor_count"] = len(actor_dirs)
                
                elif key == "archive_4":
                    # Count image files
                    jpg_files = glob.glob(os.path.join(data["path"], "**", "*.jpg"), recursive=True)
                    data["file_count"] = len(jpg_files)
                    # Check for train/test split
                    train_dir = os.path.join(data["path"], "train")
                    test_dir = os.path.join(data["path"], "test")
                    data["has_train_test_split"] = os.path.exists(train_dir) and os.path.exists(test_dir)
        
        return info
    
    def print_dataset_summary(self):
        """Print a summary of all available datasets"""
        print("=" * 70)
        print("DATASET SUMMARY")
        print("=" * 70)
        print()
        
        info = self.get_archive_info()
        
        for key, data in info.items():
            print(f"📁 {key.upper().replace('_', ' ')}")
            print(f"   Type: {data['type'].upper()}")
            print(f"   Format: {data['format']}")
            print(f"   Description: {data['description']}")
            print(f"   Status: {'✅ Available' if data['exists'] else '❌ Not Found'}")
            
            if data['exists']:
                if key == "archive_2" and "approx_rows" in data:
                    print(f"   Rows: ~{data['approx_rows']:,}")
                    if "columns" in data:
                        print(f"   Columns: {', '.join(data['columns'][:5])}...")
                
                elif key == "archive_3" and "file_count" in data:
                    print(f"   Audio Files: {data['file_count']:,}")
                    print(f"   Actors: {data['actor_count']}")
                
                elif key == "archive_4" and "file_count" in data:
                    print(f"   Image Files: {data['file_count']:,}")
                    if data.get("has_train_test_split"):
                        print(f"   Has Train/Test Split: Yes")
            
            print()
        
        print("=" * 70)

if __name__ == "__main__":
    info = DatasetInfo()
    info.print_dataset_summary()

