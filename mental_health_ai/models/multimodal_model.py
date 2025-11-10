"""
Multimodal Model for Mental Health Analysis
Combines text, audio, and image models for comprehensive analysis
"""

import os
import sys
import numpy as np
from tensorflow.keras.models import Model
from tensorflow.keras.layers import Input, Dense, Dropout, concatenate
from tensorflow.keras.optimizers import Adam
from tensorflow.keras.callbacks import EarlyStopping, ModelCheckpoint

# Add parent directory to path
sys.path.append(os.path.dirname(os.path.dirname(os.path.dirname(__file__))))

from mental_health_ai.config import MULTIMODAL_MODEL_PATH, BATCH_SIZE, EPOCHS, LEARNING_RATE, DISORDERS
from mental_health_ai.models.text_model import TextMentalHealthModel
from mental_health_ai.models.audio_model import AudioMentalHealthModel
from mental_health_ai.models.image_model import ImageMentalHealthModel

class MultimodalMentalHealthModel:
    """Multimodal mental health detection model combining text, audio, and image"""
    
    def __init__(self):
        self.model = None
        self.text_model = TextMentalHealthModel()
        self.audio_model = AudioMentalHealthModel()
        self.image_model = ImageMentalHealthModel()
        self.fusion_model = None
    
    def build_fusion_model(self, text_features_dim=64, audio_features_dim=64, image_features_dim=64):
        """Build fusion model that combines features from all modalities"""
        
        # Input layers for each modality
        text_input = Input(shape=(text_features_dim,), name='text_features')
        audio_input = Input(shape=(audio_features_dim,), name='audio_features')
        image_input = Input(shape=(image_features_dim,), name='image_features')
        
        # Process each modality
        text_dense = Dense(128, activation='relu')(text_input)
        text_dense = Dropout(0.3)(text_dense)
        text_dense = Dense(64, activation='relu')(text_dense)
        
        audio_dense = Dense(128, activation='relu')(audio_input)
        audio_dense = Dropout(0.3)(audio_dense)
        audio_dense = Dense(64, activation='relu')(audio_dense)
        
        image_dense = Dense(128, activation='relu')(image_input)
        image_dense = Dropout(0.3)(image_dense)
        image_dense = Dense(64, activation='relu')(image_dense)
        
        # Concatenate all modalities
        merged = concatenate([text_dense, audio_dense, image_dense])
        
        # Fusion layers
        fusion = Dense(256, activation='relu')(merged)
        fusion = Dropout(0.5)(fusion)
        fusion = Dense(128, activation='relu')(fusion)
        fusion = Dropout(0.3)(fusion)
        fusion = Dense(64, activation='relu')(fusion)
        
        # Output layer
        output = Dense(len(DISORDERS), activation='softmax', name='prediction')(fusion)
        
        # Create model
        model = Model(inputs=[text_input, audio_input, image_input], outputs=output)
        model.compile(
            optimizer=Adam(learning_rate=LEARNING_RATE),
            loss='categorical_crossentropy',
            metrics=['accuracy']
        )
        
        self.fusion_model = model
        return model
    
    def extract_features(self, text=None, audio_path=None, image_path=None):
        """Extract features from each modality"""
        features = {}
        
        # Text features
        if text:
            if self.text_model.model is None:
                self.text_model.load_model()
            # Get intermediate features (simplified - in production, use feature extraction layer)
            text_pred = self.text_model.predict(text)
            # Convert predictions to feature vector
            text_features = np.array([text_pred[disorder] for disorder in DISORDERS])
            features['text'] = text_features
        else:
            features['text'] = np.zeros(len(DISORDERS))
        
        # Audio features
        if audio_path and os.path.exists(audio_path):
            if self.audio_model.model is None:
                self.audio_model.load_model()
            audio_pred = self.audio_model.predict(audio_path)
            if audio_pred:
                audio_features = np.array([audio_pred[disorder] for disorder in DISORDERS])
                features['audio'] = audio_features
            else:
                features['audio'] = np.zeros(len(DISORDERS))
        else:
            features['audio'] = np.zeros(len(DISORDERS))
        
        # Image features
        if image_path and os.path.exists(image_path):
            if self.image_model.model is None:
                self.image_model.load_model()
            image_pred = self.image_model.predict(image_path)
            if image_pred:
                image_features = np.array([image_pred[disorder] for disorder in DISORDERS])
                features['image'] = image_features
            else:
                features['image'] = np.zeros(len(DISORDERS))
        else:
            features['image'] = np.zeros(len(DISORDERS))
        
        return features
    
    def predict(self, text=None, audio_path=None, image_path=None, use_fusion=True):
        """
        Predict mental health condition from multimodal inputs
        
        Args:
            text: Text input (optional)
            audio_path: Path to audio file (optional)
            image_path: Path to image file (optional)
            use_fusion: Whether to use fusion model or simple averaging
        """
        # Extract features from each modality
        features = self.extract_features(text, audio_path, image_path)
        
        if use_fusion and self.fusion_model:
            # Use fusion model
            text_features = features['text'].reshape(1, -1)
            audio_features = features['audio'].reshape(1, -1)
            image_features = features['image'].reshape(1, -1)
            
            predictions = self.fusion_model.predict([text_features, audio_features, image_features])[0]
        else:
            # Simple weighted averaging
            weights = {'text': 0.4, 'audio': 0.3, 'image': 0.3}
            predictions = (
                weights['text'] * features['text'] +
                weights['audio'] * features['audio'] +
                weights['image'] * features['image']
            )
            # Normalize
            predictions = predictions / np.sum(predictions)
        
        # Get results
        results = {}
        for i, disorder in enumerate(DISORDERS):
            results[disorder] = float(predictions[i])
        
        # Add individual modality results
        results['modalities'] = {
            'text': {disorder: float(features['text'][i]) for i, disorder in enumerate(DISORDERS)},
            'audio': {disorder: float(features['audio'][i]) for i, disorder in enumerate(DISORDERS)},
            'image': {disorder: float(features['image'][i]) for i, disorder in enumerate(DISORDERS)}
        }
        
        return results
    
    def explain_prediction(self, text=None, audio_path=None, image_path=None):
        """Explain multimodal prediction"""
        results = self.predict(text, audio_path, image_path)
        
        # Get primary prediction
        primary_disorder = max(results, key=lambda k: results[k] if k != 'modalities' else 0)
        primary_confidence = results[primary_disorder]
        
        # Get modality contributions
        modality_contributions = {}
        for modality, scores in results['modalities'].items():
            modality_contributions[modality] = max(scores, key=scores.get)
        
        explanation = {
            "primary_prediction": primary_disorder,
            "confidence": primary_confidence,
            "all_scores": {k: v for k, v in results.items() if k != 'modalities'},
            "modality_contributions": modality_contributions,
            "explanation": f"The model predicts {primary_disorder} with {primary_confidence:.2%} confidence. "
                          f"Contributions: Text suggests {modality_contributions.get('text', 'N/A')}, "
                          f"Audio suggests {modality_contributions.get('audio', 'N/A')}, "
                          f"Image suggests {modality_contributions.get('image', 'N/A')}."
        }
        
        return explanation
    
    def load_models(self):
        """Load all individual models"""
        try:
            self.text_model.load_model()
        except:
            print("Text model not found")
        
        try:
            self.audio_model.load_model()
        except:
            print("Audio model not found")
        
        try:
            self.image_model.load_model()
        except:
            print("Image model not found")
        
        # Load fusion model if exists
        if os.path.exists(MULTIMODAL_MODEL_PATH):
            from tensorflow.keras.models import load_model
            self.fusion_model = load_model(MULTIMODAL_MODEL_PATH)

