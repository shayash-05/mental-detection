"""
Text Model for Mental Health Analysis
NLP model for detecting depression, anxiety, and stress from text
"""

import os
import sys
import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
from tensorflow.keras.models import Model
from tensorflow.keras.layers import Input, Embedding, LSTM, Dense, Dropout, Bidirectional, GlobalMaxPooling1D
from tensorflow.keras.preprocessing.text import Tokenizer
from tensorflow.keras.preprocessing.sequence import pad_sequences
from tensorflow.keras.optimizers import Adam
from tensorflow.keras.callbacks import EarlyStopping, ModelCheckpoint
import pickle

# Add parent directory to path
sys.path.append(os.path.dirname(os.path.dirname(os.path.dirname(__file__))))

from mental_health_ai.config import TEXT_MODEL_PATH, TEXT_MAX_LENGTH, BATCH_SIZE, EPOCHS, LEARNING_RATE, DISORDERS

class TextMentalHealthModel:
    """Text-based mental health detection model"""
    
    def __init__(self, vocab_size=10000, embedding_dim=128, lstm_units=64):
        self.vocab_size = vocab_size
        self.embedding_dim = embedding_dim
        self.lstm_units = lstm_units
        self.model = None
        self.tokenizer = None
        self.label_encoder = LabelEncoder()
        self.max_length = TEXT_MAX_LENGTH
    
    def build_model(self, input_length):
        """Build the text classification model"""
        # Input layer
        input_layer = Input(shape=(input_length,), name='text_input')
        
        # Embedding layer
        embedding = Embedding(self.vocab_size, self.embedding_dim, input_length=input_length)(input_layer)
        
        # Bidirectional LSTM
        lstm = Bidirectional(LSTM(self.lstm_units, return_sequences=True))(embedding)
        lstm = Dropout(0.3)(lstm)
        
        # Global max pooling
        pooled = GlobalMaxPooling1D()(lstm)
        
        # Dense layers
        dense = Dense(128, activation='relu')(pooled)
        dense = Dropout(0.5)(dense)
        dense = Dense(64, activation='relu')(dense)
        dense = Dropout(0.3)(dense)
        
        # Output layer (multi-class classification)
        output = Dense(len(DISORDERS), activation='softmax', name='prediction')(dense)
        
        # Create model
        model = Model(inputs=input_layer, outputs=output)
        model.compile(
            optimizer=Adam(learning_rate=LEARNING_RATE),
            loss='categorical_crossentropy',
            metrics=['accuracy']
        )
        
        self.model = model
        return model
    
    def prepare_data(self, texts, labels):
        """Prepare text data for training"""
        # Initialize tokenizer
        if self.tokenizer is None:
            self.tokenizer = Tokenizer(num_words=self.vocab_size, oov_token='<OOV>')
            self.tokenizer.fit_on_texts(texts)
        
        # Convert texts to sequences
        sequences = self.tokenizer.texts_to_sequences(texts)
        X = pad_sequences(sequences, maxlen=self.max_length, padding='post', truncating='post')
        
        # Encode labels
        y_encoded = self.label_encoder.fit_transform(labels)
        from tensorflow.keras.utils import to_categorical
        y = to_categorical(y_encoded, num_classes=len(DISORDERS))
        
        return X, y
    
    def train(self, texts, labels, validation_split=0.2):
        """Train the model"""
        # Prepare data
        X, y = self.prepare_data(texts, labels)
        
        # Split data
        X_train, X_val, y_train, y_val = train_test_split(X, y, test_size=validation_split, random_state=42, stratify=y)
        
        # Build model
        self.build_model(self.max_length)
        
        # Callbacks
        callbacks = [
            EarlyStopping(monitor='val_loss', patience=5, restore_best_weights=True),
            ModelCheckpoint(TEXT_MODEL_PATH, monitor='val_loss', save_best_only=True)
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
        
        # Save tokenizer
        tokenizer_path = TEXT_MODEL_PATH.replace('.h5', '_tokenizer.pkl')
        with open(tokenizer_path, 'wb') as f:
            pickle.dump(self.tokenizer, f)
        
        # Save label encoder
        encoder_path = TEXT_MODEL_PATH.replace('.h5', '_label_encoder.pkl')
        with open(encoder_path, 'wb') as f:
            pickle.dump(self.label_encoder, f)
        
        return history
    
    def predict(self, text):
        """Predict mental health condition from text"""
        if self.model is None:
            self.load_model()
        
        # Preprocess text
        sequences = self.tokenizer.texts_to_sequences([text])
        X = pad_sequences(sequences, maxlen=self.max_length, padding='post', truncating='post')
        
        # Predict
        predictions = self.model.predict(X)[0]
        
        # Get results
        results = {}
        for i, disorder in enumerate(DISORDERS):
            results[disorder] = float(predictions[i])
        
        return results
    
    def explain_prediction(self, text, top_k=3):
        """Explain prediction by showing important words"""
        if self.model is None:
            self.load_model()
        
        # Tokenize text
        words = text.split()
        sequences = self.tokenizer.texts_to_sequences([text])
        X = pad_sequences(sequences, maxlen=self.max_length, padding='post', truncating='post')
        
        # Get prediction
        predictions = self.model.predict(X)[0]
        predicted_class_idx = np.argmax(predictions)
        predicted_class = DISORDERS[predicted_class_idx]
        confidence = predictions[predicted_class_idx]
        
        # Simple explanation (in production, use LIME or SHAP)
        explanation = {
            "predicted_class": predicted_class,
            "confidence": float(confidence),
            "all_scores": {disorder: float(pred) for disorder, pred in zip(DISORDERS, predictions)},
            "key_words": words[:10],  # Simplified - in production, use attention weights
            "explanation": f"The model predicts {predicted_class} with {confidence:.2%} confidence. Key indicators in the text suggest this condition."
        }
        
        return explanation
    
    def load_model(self):
        """Load trained model"""
        from tensorflow.keras.models import load_model
        self.model = load_model(TEXT_MODEL_PATH)
        
        # Load tokenizer
        tokenizer_path = TEXT_MODEL_PATH.replace('.h5', '_tokenizer.pkl')
        with open(tokenizer_path, 'rb') as f:
            self.tokenizer = pickle.load(f)
        
        # Load label encoder
        encoder_path = TEXT_MODEL_PATH.replace('.h5', '_label_encoder.pkl')
        with open(encoder_path, 'rb') as f:
            self.label_encoder = pickle.load(f)

if __name__ == "__main__":
    # Example usage
    model = TextMentalHealthModel()
    
    # Sample data
    texts = [
        "I feel so hopeless and empty inside.",
        "I can't stop worrying about everything.",
        "Work is so overwhelming.",
        "Had a great day today!",
    ]
    labels = ["depression", "anxiety", "stress", "normal"]
    
    # Train model
    model.train(texts * 10, labels * 10)  # Repeat for more data
    print("Text model trained successfully!")

