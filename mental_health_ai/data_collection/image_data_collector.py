"""
Image Data Collector for Mental Health Analysis
Processes facial images for expression analysis
"""

import os
import sys
import cv2
import numpy as np
import json
from typing import List, Dict
from datetime import datetime
from PIL import Image

# Add parent directory to path
sys.path.append(os.path.dirname(os.path.dirname(os.path.dirname(__file__))))

from mental_health_ai.config import IMAGE_DATA_DIR, IMAGE_SIZE

class ImageDataCollector:
    """Collects and processes image data for mental health analysis"""
    
    def __init__(self):
        self.image_data_dir = IMAGE_DATA_DIR
        self.image_size = IMAGE_SIZE
        os.makedirs(self.image_data_dir, exist_ok=True)
    
    def process_image_file(self, image_path: str, label: str = "unknown"):
        """
        Process a single image file
        
        Args:
            image_path: Path to image file
            label: Label for the image (depression, anxiety, stress, normal)
        """
        try:
            # Load image
            img = cv2.imread(image_path)
            if img is None:
                return None
            
            # Resize image
            img_resized = cv2.resize(img, self.image_size)
            
            # Convert to RGB
            img_rgb = cv2.cvtColor(img_resized, cv2.COLOR_BGR2RGB)
            
            # Extract features
            features = self.extract_features(img_rgb)
            
            return {
                "file_path": image_path,
                "label": label,
                "features": features,
                "image_shape": img_rgb.shape,
                "timestamp": datetime.now().isoformat()
            }
        except Exception as e:
            print(f"Error processing image file {image_path}: {str(e)}")
            return None
    
    def extract_features(self, image: np.ndarray) -> Dict:
        """
        Extract image features for mental health analysis
        
        Args:
            image: Image array (RGB)
        """
        features = {}
        
        # Basic statistics
        features["mean_intensity"] = np.mean(image)
        features["std_intensity"] = np.std(image)
        features["min_intensity"] = np.min(image)
        features["max_intensity"] = np.max(image)
        
        # Color channel statistics
        for i, color in enumerate(["red", "green", "blue"]):
            channel = image[:, :, i]
            features[f"{color}_mean"] = np.mean(channel)
            features[f"{color}_std"] = np.std(channel)
        
        # Edge detection (facial expressions often show in edges)
        gray = cv2.cvtColor(image, cv2.COLOR_RGB2GRAY)
        edges = cv2.Canny(gray, 50, 150)
        features["edge_density"] = np.sum(edges > 0) / (edges.shape[0] * edges.shape[1])
        
        # Histogram features
        hist = cv2.calcHist([image], [0, 1, 2], None, [8, 8, 8], [0, 256, 0, 256, 0, 256])
        features["histogram_mean"] = np.mean(hist)
        features["histogram_std"] = np.std(hist)
        
        return features
    
    def detect_faces(self, image_path: str):
        """
        Detect faces in image using OpenCV
        
        Args:
            image_path: Path to image file
        """
        try:
            # Load image
            img = cv2.imread(image_path)
            gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
            
            # Load face cascade
            face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')
            
            # Detect faces
            faces = face_cascade.detectMultiScale(gray, 1.1, 4)
            
            return faces
        except Exception as e:
            print(f"Error detecting faces: {str(e)}")
            return []
    
    def process_directory(self, directory_path: str, label_mapping: Dict[str, str] = None):
        """
        Process all image files in a directory
        
        Args:
            directory_path: Path to directory containing image files
            label_mapping: Dictionary mapping file patterns to labels
        """
        image_files = []
        
        # Walk through directory
        for root, dirs, files in os.walk(directory_path):
            for file in files:
                if file.endswith(('.jpg', '.jpeg', '.png', '.bmp')):
                    image_path = os.path.join(root, file)
                    
                    # Determine label from file path or mapping
                    label = "unknown"
                    if label_mapping:
                        for pattern, lbl in label_mapping.items():
                            if pattern in image_path.lower():
                                label = lbl
                                break
                    else:
                        # Try to infer from directory structure
                        if "depression" in image_path.lower() or "sad" in image_path.lower():
                            label = "depression"
                        elif "anxiety" in image_path.lower() or "worried" in image_path.lower():
                            label = "anxiety"
                        elif "stress" in image_path.lower() or "stressed" in image_path.lower():
                            label = "stress"
                        elif "normal" in image_path.lower() or "happy" in image_path.lower() or "neutral" in image_path.lower():
                            label = "normal"
                    
                    # Process image file
                    image_data = self.process_image_file(image_path, label)
                    if image_data:
                        image_files.append(image_data)
        
        # Save processed data
        output_path = os.path.join(self.image_data_dir, "processed_image_data.json")
        with open(output_path, "w", encoding="utf-8") as f:
            json.dump(image_files, f, indent=2, ensure_ascii=False)
        
        return image_files

if __name__ == "__main__":
    import sys
    sys.path.append(os.path.dirname(os.path.dirname(os.path.dirname(__file__))))
    from config import BASE_DIR
    
    collector = ImageDataCollector()
    
    # Process existing image data from archive folder
    archive_path = os.path.join(BASE_DIR, "archive (4)")
    if os.path.exists(archive_path):
        print(f"Processing image files from {archive_path}...")
        collector.process_directory(archive_path)
        print("Image data processing completed!")
    else:
        print(f"Image data directory not found at {archive_path}. Please check the path.")

