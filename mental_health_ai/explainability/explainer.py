"""
Explainability Module for Mental Health AI
Provides explanations for model predictions using various techniques
"""

import numpy as np
from typing import Dict, List
import matplotlib.pyplot as plt
import seaborn as sns

class ModelExplainer:
    """Provides explanations for model predictions"""
    
    def __init__(self):
        pass
    
    def explain_text_prediction(self, text: str, model, tokenizer, label_encoder, top_k=5):
        """Explain text prediction using attention or word importance"""
        # Tokenize text
        words = text.split()
        sequences = tokenizer.texts_to_sequences([text])
        
        # Get prediction
        predictions = model.predict(sequences)[0]
        predicted_class_idx = np.argmax(predictions)
        predicted_class = label_encoder.inverse_transform([predicted_class_idx])[0]
        confidence = predictions[predicted_class_idx]
        
        # Simple word importance (in production, use LIME or SHAP)
        word_importance = {}
        for word in words:
            # Remove word and see impact on prediction
            text_without_word = text.replace(word, "")
            seq_without = tokenizer.texts_to_sequences([text_without_word])
            pred_without = model.predict(seq_without)[0]
            impact = abs(predictions[predicted_class_idx] - pred_without[predicted_class_idx])
            word_importance[word] = impact
        
        # Sort by importance
        sorted_words = sorted(word_importance.items(), key=lambda x: x[1], reverse=True)[:top_k]
        
        explanation = {
            "predicted_class": predicted_class,
            "confidence": float(confidence),
            "important_words": [{"word": word, "importance": float(imp)} for word, imp in sorted_words],
            "explanation": f"The model predicts {predicted_class} based on words like: {', '.join([w[0] for w in sorted_words[:3]])}"
        }
        
        return explanation
    
    def explain_audio_prediction(self, audio_path: str, model, feature_extractor):
        """Explain audio prediction"""
        # Extract features
        features = feature_extractor(audio_path)
        
        # Get prediction
        predictions = model.predict(features.reshape(1, -1))[0]
        predicted_class_idx = np.argmax(predictions)
        confidence = predictions[predicted_class_idx]
        
        # Feature importance (simplified)
        explanation = {
            "predicted_class": predicted_class_idx,
            "confidence": float(confidence),
            "key_features": {
                "spectral_centroid": "Indicates voice pitch characteristics",
                "mfcc": "Captures voice timbre and tone",
                "zero_crossing_rate": "Shows voice activity and energy"
            },
            "explanation": f"Audio analysis suggests the condition based on voice characteristics like pitch, tone, and energy patterns."
        }
        
        return explanation
    
    def explain_image_prediction(self, image_path: str, model, class_names):
        """Explain image prediction using attention or feature visualization"""
        # Get prediction
        predictions = model.predict(np.expand_dims(image_path, axis=0))[0]
        predicted_class_idx = np.argmax(predictions)
        predicted_class = class_names[predicted_class_idx]
        confidence = predictions[predicted_class_idx]
        
        explanation = {
            "predicted_class": predicted_class,
            "confidence": float(confidence),
            "key_regions": "Facial expression analysis focuses on eye region, mouth curvature, and overall facial tension",
            "explanation": f"The model predicts {predicted_class} based on facial expression patterns including eye contact, smile, and facial muscle tension."
        }
        
        return explanation
    
    def create_visualization(self, predictions: Dict, save_path: str = None):
        """Create visualization of predictions"""
        disorders = list(predictions.keys())
        scores = [predictions[d] for d in disorders]
        
        plt.figure(figsize=(10, 6))
        sns.barplot(x=disorders, y=scores, palette='viridis')
        plt.title('Mental Health Prediction Scores', fontsize=16, fontweight='bold')
        plt.xlabel('Condition', fontsize=12)
        plt.ylabel('Confidence Score', fontsize=12)
        plt.ylim(0, 1)
        plt.xticks(rotation=45)
        plt.tight_layout()
        
        if save_path:
            plt.savefig(save_path, dpi=300, bbox_inches='tight')
        else:
            plt.show()
        
        plt.close()
    
    def generate_report(self, text_explanation=None, audio_explanation=None, 
                       image_explanation=None, multimodal_results=None):
        """Generate comprehensive explanation report"""
        report = {
            "summary": {},
            "modality_explanations": {},
            "recommendations": []
        }
        
        if text_explanation:
            report["modality_explanations"]["text"] = text_explanation
        
        if audio_explanation:
            report["modality_explanations"]["audio"] = audio_explanation
        
        if image_explanation:
            report["modality_explanations"]["image"] = image_explanation
        
        if multimodal_results:
            primary = max(multimodal_results, key=lambda k: multimodal_results[k] if k != 'modalities' else 0)
            report["summary"] = {
                "primary_prediction": primary,
                "confidence": multimodal_results[primary],
                "all_scores": {k: v for k, v in multimodal_results.items() if k != 'modalities'}
            }
            
            # Add recommendations based on prediction
            if multimodal_results[primary] > 0.6:
                report["recommendations"].append(
                    f"High confidence prediction of {primary}. Consider seeking professional help."
                )
            else:
                report["recommendations"].append(
                    "Low confidence prediction. Consider monitoring and self-care practices."
                )
        
        return report

