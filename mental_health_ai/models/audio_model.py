"""
Audio Model for Mental Health Analysis
Audio processing model for detecting depression, anxiety, and stress from voice
"""

import os
import sys
import numpy as np
import librosa
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder, StandardScaler
from tensorflow.keras.models import Model, Sequential
from tensorflow.keras.layers import Dense, Dropout, Conv1D, MaxPooling1D, Flatten, LSTM, Input, concatenate, GlobalMaxPooling1D
from tensorflow.keras.optimizers import Adam
from tensorflow.keras.callbacks import EarlyStopping, ModelCheckpoint
import pickle

# Add parent directory to path
sys.path.append(os.path.dirname(os.path.dirname(os.path.dirname(__file__))))

from mental_health_ai.config import AUDIO_MODEL_PATH, AUDIO_SAMPLE_RATE, AUDIO_DURATION, BATCH_SIZE, EPOCHS, LEARNING_RATE, DISORDERS

class AudioMentalHealthModel:
    """Audio-based mental health detection model"""
    
    def __init__(self):
        self.model = None
        self.label_encoder = LabelEncoder()
        self.scaler = StandardScaler()
        self.sample_rate = AUDIO_SAMPLE_RATE
        self.duration = AUDIO_DURATION
    
    def extract_features(self, audio_path: str) -> np.ndarray:
        """Extract features from audio file"""
        try:
            # Load audio
            y, sr = librosa.load(audio_path, sr=self.sample_rate, duration=self.duration)
            
            # Extract multiple feature types - ensure all are scalars or flattened
            features = []
            
            # MFCC features (13 coefficients)
            mfccs = librosa.feature.mfcc(y=y, sr=sr, n_mfcc=13)
            # Get mean and std for each coefficient (26 features total)
            for i in range(13):
                features.append(float(mfccs[i].mean()))
                features.append(float(mfccs[i].std()))
            
            # Chroma features (12 pitch classes)
            chroma = librosa.feature.chroma_stft(y=y, sr=sr)
            # Get mean for each chroma (12 features)
            for i in range(chroma.shape[0]):
                features.append(float(chroma[i].mean()))
            
            # Spectral centroid (mean and std)
            spectral_centroid = librosa.feature.spectral_centroid(y=y, sr=sr)[0]
            features.append(float(spectral_centroid.mean()))
            features.append(float(spectral_centroid.std()))
            
            # Zero crossing rate (mean and std)
            zcr = librosa.feature.zero_crossing_rate(y)[0]
            features.append(float(zcr.mean()))
            features.append(float(zcr.std()))
            
            # Tempo (single value)
            try:
                tempo, _ = librosa.beat.beat_track(y=y, sr=sr, hop_length=512)
                features.append(float(tempo))
            except:
                features.append(120.0)  # Default tempo if extraction fails
            
            # Tonnetz (6 features)
            try:
                tonnetz = librosa.feature.tonnetz(y=librosa.effects.harmonic(y), sr=sr)
                for i in range(tonnetz.shape[0]):
                    features.append(float(tonnetz[i].mean()))
            except:
                # If tonnetz fails, add zeros
                features.extend([0.0] * 6)
            
            # Convert to numpy array - all features are now scalars
            feature_array = np.array(features, dtype=np.float32)
            
            return feature_array
        except Exception as e:
            print(f"Error extracting features from {audio_path}: {str(e)}")
            return None
    
    def extract_mel_spectrogram(self, audio_path: str) -> np.ndarray:
        """Extract mel spectrogram for CNN input"""
        try:
            y, sr = librosa.load(audio_path, sr=self.sample_rate, duration=self.duration)
            mel_spec = librosa.feature.melspectrogram(y=y, sr=sr, n_mels=128)
            mel_spec_db = librosa.power_to_db(mel_spec, ref=np.max)
            return mel_spec_db
        except Exception as e:
            print(f"Error extracting mel spectrogram: {str(e)}")
            return None
    
    def build_model(self, input_shape=None, use_cnn=True):
        """Build the audio classification model"""
        if use_cnn:
            # CNN-based model for mel spectrograms
            model = Sequential([
                Input(shape=input_shape),
                Conv1D(64, 3, activation='relu'),
                MaxPooling1D(2),
                Conv1D(128, 3, activation='relu'),
                MaxPooling1D(2),
                Conv1D(256, 3, activation='relu'),
                GlobalMaxPooling1D(),
                Dense(128, activation='relu'),
                Dropout(0.5),
                Dense(64, activation='relu'),
                Dropout(0.3),
                Dense(len(DISORDERS), activation='softmax')
            ])
        else:
            # Dense model for extracted features
            model = Sequential([
                Input(shape=(input_shape,)),
                Dense(256, activation='relu'),
                Dropout(0.5),
                Dense(128, activation='relu'),
                Dropout(0.3),
                Dense(64, activation='relu'),
                Dropout(0.2),
                Dense(len(DISORDERS), activation='softmax')
            ])
        
        model.compile(
            optimizer=Adam(learning_rate=LEARNING_RATE),
            loss='categorical_crossentropy',
            metrics=['accuracy']
        )
        
        self.model = model
        return model
    
    def prepare_data(self, audio_paths, labels, use_cnn=True):
        """Prepare audio data for training"""
        X = []
        y = []
        
        print(f"Processing {len(audio_paths)} audio files...")
        successful = 0
        failed = 0
        
        for idx, (audio_path, label) in enumerate(zip(audio_paths, labels)):
            if (idx + 1) % 100 == 0:
                print(f"Processed {idx + 1}/{len(audio_paths)} files (successful: {successful}, failed: {failed})")
            
            if use_cnn:
                features = self.extract_mel_spectrogram(audio_path)
            else:
                features = self.extract_features(audio_path)
            
            if features is not None:
                # Ensure features is 1D array for non-CNN
                if not use_cnn:
                    if len(features.shape) > 1:
                        features = features.flatten()
                    # Ensure it's a numpy array
                    features = np.array(features, dtype=np.float32)
                
                X.append(features)
                y.append(label)
                successful += 1
            else:
                failed += 1
        
        print(f"Successfully processed {successful} files, failed: {failed}")
        
        if len(X) == 0:
            print("ERROR: No valid audio features extracted!")
            return None, None
        
        # Convert to numpy array
        try:
            X = np.array(X, dtype=np.float32)
        except ValueError as e:
            print(f"Error creating feature array: {str(e)}")
            print(f"Feature shapes: {[x.shape if hasattr(x, 'shape') else type(x) for x in X[:5]]}")
            # Try to pad/truncate features to same length
            if not use_cnn:
                # Find max feature length
                max_len = max(len(x) if hasattr(x, '__len__') else 1 for x in X)
                # Pad all features to same length
                X_padded = []
                for x in X:
                    if hasattr(x, '__len__'):
                        x_arr = np.array(x, dtype=np.float32).flatten()
                        if len(x_arr) < max_len:
                            x_arr = np.pad(x_arr, (0, max_len - len(x_arr)), mode='constant')
                        elif len(x_arr) > max_len:
                            x_arr = x_arr[:max_len]
                        X_padded.append(x_arr)
                    else:
                        X_padded.append(np.array([float(x)], dtype=np.float32))
                X = np.array(X_padded, dtype=np.float32)
            else:
                raise e
        
        # Reshape for CNN if needed
        if use_cnn and len(X.shape) == 2:
            X = X.reshape(X.shape[0], X.shape[1], 1)
        
        # Encode labels
        y_encoded = self.label_encoder.fit_transform(y)
        from tensorflow.keras.utils import to_categorical
        y = to_categorical(y_encoded, num_classes=len(DISORDERS))
        
        # Scale features if not using CNN
        if not use_cnn:
            X = self.scaler.fit_transform(X)
        
        print(f"Final feature array shape: {X.shape}")
        return X, y
    
    def train(self, audio_paths, labels, validation_split=0.2, use_cnn=False):
        """Train the model"""
        # Prepare data
        X, y = self.prepare_data(audio_paths, labels, use_cnn=use_cnn)
        
        if X is None or len(X) == 0:
            print("ERROR: No valid audio data found!")
            print("Please check:")
            print("1. Audio files are accessible")
            print("2. Audio files are in correct format (WAV)")
            print("3. librosa can read the files")
            return None
        
        # Split data
        X_train, X_val, y_train, y_val = train_test_split(X, y, test_size=validation_split, random_state=42, stratify=y)
        
        print(f"Training set shape: {X_train.shape}")
        print(f"Validation set shape: {X_val.shape}")
        print(f"Number of classes: {len(DISORDERS)}")
        
        # Build model
        if use_cnn:
            input_shape = X_train.shape[1:]
        else:
            input_shape = X_train.shape[1]
        
        self.build_model(input_shape=input_shape, use_cnn=use_cnn)
        
        # Callbacks
        callbacks = [
            EarlyStopping(monitor='val_loss', patience=5, restore_best_weights=True),
            ModelCheckpoint(AUDIO_MODEL_PATH, monitor='val_loss', save_best_only=True)
        ]
        
        # Train model
        history = self.model.fit(
            X_train, y_train,
            batch_size=BATCH_SIZE,
            epochs=EPOCHS,
            validation_data=(X_val, y_val),
            callbacks=callbacks,
            verbose=1
        )
        
        # Save scaler and label encoder
        if not use_cnn:
            scaler_path = AUDIO_MODEL_PATH.replace('.h5', '_scaler.pkl')
            with open(scaler_path, 'wb') as f:
                pickle.dump(self.scaler, f)
        
        encoder_path = AUDIO_MODEL_PATH.replace('.h5', '_label_encoder.pkl')
        with open(encoder_path, 'wb') as f:
            pickle.dump(self.label_encoder, f)
        
        return history
    
    def predict(self, audio_path, use_cnn=False):
        """Predict mental health condition from audio"""
        if self.model is None:
            self.load_model()
        
        # Extract features
        if use_cnn:
            features = self.extract_mel_spectrogram(audio_path)
            if features is not None:
                features = features.reshape(1, features.shape[0], features.shape[1], 1)
        else:
            features = self.extract_features(audio_path)
            if features is not None:
                features = self.scaler.transform([features])
        
        if features is None:
            return None
        
        # Predict
        predictions = self.model.predict(features)[0]
        
        # Get results
        results = {}
        for i, disorder in enumerate(DISORDERS):
            results[disorder] = float(predictions[i])
        
        return results
    
    def load_model(self):
        """Load trained model"""
        from tensorflow.keras.models import load_model
        self.model = load_model(AUDIO_MODEL_PATH)
        
        # Load scaler
        scaler_path = AUDIO_MODEL_PATH.replace('.h5', '_scaler.pkl')
        if os.path.exists(scaler_path):
            with open(scaler_path, 'rb') as f:
                self.scaler = pickle.load(f)
        
        # Load label encoder
        encoder_path = AUDIO_MODEL_PATH.replace('.h5', '_label_encoder.pkl')
        with open(encoder_path, 'rb') as f:
            self.label_encoder = pickle.load(f)


