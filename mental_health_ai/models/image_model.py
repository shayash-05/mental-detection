"""
Image Model for Mental Health Analysis
Computer vision model for detecting depression, anxiety, and stress from facial expressions
"""

import os
import sys
import numpy as np
import cv2
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
from tensorflow.keras.models import Model, Sequential
from tensorflow.keras.layers import Dense, Dropout, Conv2D, MaxPooling2D, Flatten, Input, GlobalAveragePooling2D
from tensorflow.keras.applications import VGG16, ResNet50
from tensorflow.keras.optimizers import Adam
from tensorflow.keras.callbacks import EarlyStopping, ModelCheckpoint
from tensorflow.keras.preprocessing.image import ImageDataGenerator
import pickle

# Add parent directory to path
sys.path.append(os.path.dirname(os.path.dirname(os.path.dirname(__file__))))

from mental_health_ai.config import IMAGE_MODEL_PATH, IMAGE_SIZE, BATCH_SIZE, EPOCHS, LEARNING_RATE, DISORDERS

class ImageMentalHealthModel:
    """Image-based mental health detection model"""
    
    def __init__(self, use_transfer_learning=True, base_model='vgg16'):
        self.model = None
        self.label_encoder = LabelEncoder()
        self.use_transfer_learning = use_transfer_learning
        self.base_model_name = base_model
        self.image_size = IMAGE_SIZE
    
    def load_and_preprocess_image(self, image_path: str) -> np.ndarray:
        """Load and preprocess image"""
        try:
            img = cv2.imread(image_path)
            if img is None:
                return None
            
            # Resize
            img = cv2.resize(img, self.image_size)
            
            # Convert BGR to RGB
            img = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
            
            # Normalize
            img = img.astype('float32') / 255.0
            
            return img
        except Exception as e:
            print(f"Error loading image {image_path}: {str(e)}")
            return None
    
    def build_model(self, input_shape):
        """Build the image classification model"""
        if self.use_transfer_learning:
            # Use transfer learning with pre-trained model
            if self.base_model_name == 'vgg16':
                base_model = VGG16(weights='imagenet', include_top=False, input_shape=input_shape)
            elif self.base_model_name == 'resnet50':
                base_model = ResNet50(weights='imagenet', include_top=False, input_shape=input_shape)
            else:
                base_model = VGG16(weights='imagenet', include_top=False, input_shape=input_shape)
            
            # Freeze base model layers
            base_model.trainable = False
            
            # Add custom layers
            inputs = Input(shape=input_shape)
            x = base_model(inputs, training=False)
            x = GlobalAveragePooling2D()(x)
            x = Dense(256, activation='relu')(x)
            x = Dropout(0.5)(x)
            x = Dense(128, activation='relu')(x)
            x = Dropout(0.3)(x)
            outputs = Dense(len(DISORDERS), activation='softmax')(x)
            
            model = Model(inputs, outputs)
        else:
            # Custom CNN model
            model = Sequential([
                Input(shape=input_shape),
                Conv2D(32, (3, 3), activation='relu'),
                MaxPooling2D(2, 2),
                Conv2D(64, (3, 3), activation='relu'),
                MaxPooling2D(2, 2),
                Conv2D(128, (3, 3), activation='relu'),
                MaxPooling2D(2, 2),
                Conv2D(128, (3, 3), activation='relu'),
                MaxPooling2D(2, 2),
                Flatten(),
                Dense(512, activation='relu'),
                Dropout(0.5),
                Dense(256, activation='relu'),
                Dropout(0.3),
                Dense(len(DISORDERS), activation='softmax')
            ])
        
        model.compile(
            optimizer=Adam(learning_rate=LEARNING_RATE),
            loss='categorical_crossentropy',
            metrics=['accuracy']
        )
        
        self.model = model
        return model
    
    def prepare_data(self, image_paths, labels):
        """Prepare image data for training"""
        X = []
        y = []
        
        for image_path, label in zip(image_paths, labels):
            img = self.load_and_preprocess_image(image_path)
            if img is not None:
                X.append(img)
                y.append(label)
        
        X = np.array(X)
        
        # Encode labels
        y_encoded = self.label_encoder.fit_transform(y)
        from tensorflow.keras.utils import to_categorical
        y = to_categorical(y_encoded, num_classes=len(DISORDERS))
        
        return X, y
    
    def train(self, image_paths, labels, validation_split=0.2):
        """Train the model"""
        # Prepare data
        X, y = self.prepare_data(image_paths, labels)
        
        if len(X) == 0:
            print("No valid image data found!")
            return None
        
        # Split data
        X_train, X_val, y_train, y_val = train_test_split(X, y, test_size=validation_split, random_state=42, stratify=y)
        
        # Build model
        input_shape = X_train.shape[1:]
        self.build_model(input_shape)
        
        # Data augmentation
        datagen = ImageDataGenerator(
            rotation_range=20,
            width_shift_range=0.2,
            height_shift_range=0.2,
            horizontal_flip=True,
            zoom_range=0.2
        )
        
        # Callbacks
        callbacks = [
            EarlyStopping(monitor='val_loss', patience=5, restore_best_weights=True),
            ModelCheckpoint(IMAGE_MODEL_PATH, monitor='val_loss', save_best_only=True)
        ]
        
        # Train model
        history = self.model.fit(
            datagen.flow(X_train, y_train, batch_size=BATCH_SIZE),
            steps_per_epoch=len(X_train) // BATCH_SIZE,
            epochs=EPOCHS,
            validation_data=(X_val, y_val),
            callbacks=callbacks,
            verbose=1
        )
        
        # Save label encoder
        encoder_path = IMAGE_MODEL_PATH.replace('.h5', '_label_encoder.pkl')
        with open(encoder_path, 'wb') as f:
            pickle.dump(self.label_encoder, f)
        
        return history
    
    def predict(self, image_path):
        """Predict mental health condition from image"""
        if self.model is None:
            self.load_model()
        
        # Load and preprocess image
        img = self.load_and_preprocess_image(image_path)
        if img is None:
            return None
        
        img = np.expand_dims(img, axis=0)
        
        # Predict
        predictions = self.model.predict(img)[0]
        
        # Get results
        results = {}
        for i, disorder in enumerate(DISORDERS):
            results[disorder] = float(predictions[i])
        
        return results
    
    def load_model(self):
        """Load trained model"""
        from tensorflow.keras.models import load_model
        self.model = load_model(IMAGE_MODEL_PATH)
        
        # Load label encoder
        encoder_path = IMAGE_MODEL_PATH.replace('.h5', '_label_encoder.pkl')
        if os.path.exists(encoder_path):
            with open(encoder_path, 'rb') as f:
                self.label_encoder = pickle.load(f)

