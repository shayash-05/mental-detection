"""
Quick Start Script for Mental Health AI System
Demonstrates basic usage of the system
"""

import os
import sys

# Add current directory to path
sys.path.append(os.path.dirname(__file__))

from mental_health_ai.models.multimodal_model import MultimodalMentalHealthModel
from mental_health_ai.data_collection.text_data_collector import TextDataCollector

def main():
    print("=" * 60)
    print("AI Mental Health Detection System - Quick Start")
    print("=" * 60)
    print()
    
    # Initialize model
    print("Initializing multimodal model...")
    model = MultimodalMentalHealthModel()
    
    # Try to load pre-trained models (if available)
    try:
        model.load_models()
        print("✓ Models loaded successfully!")
    except Exception as e:
        print(f"⚠ Models not found. Please train models first using: python mental_health_ai/train.py")
        print(f"  Error: {str(e)}")
        print()
        print("For now, creating sample text data...")
        
        # Create sample text data
        collector = TextDataCollector()
        collector.create_sample_dataset()
        print("✓ Sample text data created!")
        return
    
    print()
    print("=" * 60)
    print("Example Analysis")
    print("=" * 60)
    print()
    
    # Example 1: Text analysis
    print("Example 1: Text Analysis")
    print("-" * 60)
    sample_text = "I feel so hopeless and empty inside. Nothing brings me joy anymore."
    print(f"Text: '{sample_text}'")
    print()
    
    try:
        results = model.predict(text=sample_text)
        print("Results:")
        for disorder, score in results.items():
            if disorder != 'modalities':
                print(f"  {disorder.capitalize()}: {score:.2%}")
        
        # Get explanation
        explanation = model.explain_prediction(text=sample_text)
        print()
        print("Explanation:")
        print(f"  {explanation['explanation']}")
    except Exception as e:
        print(f"Error: {str(e)}")
        print("Please ensure models are trained first.")
    
    print()
    print("=" * 60)
    print("Next Steps:")
    print("=" * 60)
    print("1. Train models: python mental_health_ai/train.py --model all")
    print("2. Start web app: python mental_health_ai/web_app/app.py")
    print("3. Open browser: http://localhost:5000")
    print()
    print("For more information, see README.md")

if __name__ == "__main__":
    main()

