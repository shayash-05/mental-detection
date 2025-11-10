"""
Flask Web Application for Mental Health AI System
User-friendly dashboard for mental health detection
"""

from flask import Flask, render_template, request, jsonify, send_from_directory
import os
import sys
import json

# Add parent directory to path
sys.path.append(os.path.dirname(os.path.dirname(os.path.dirname(__file__))))

try:
    from mental_health_ai.models.multimodal_model import MultimodalMentalHealthModel
    from mental_health_ai.explainability.explainer import ModelExplainer
    from mental_health_ai.config import HELP_RESOURCES, DEPRESSION_THRESHOLD, ANXIETY_THRESHOLD, STRESS_THRESHOLD
except ImportError:
    # Fallback for direct execution
    import sys
    sys.path.append(os.path.dirname(os.path.dirname(os.path.dirname(__file__))))
    from mental_health_ai.models.multimodal_model import MultimodalMentalHealthModel
    from mental_health_ai.explainability.explainer import ModelExplainer
    from mental_health_ai.config import HELP_RESOURCES, DEPRESSION_THRESHOLD, ANXIETY_THRESHOLD, STRESS_THRESHOLD

app = Flask(__name__)
app.config['UPLOAD_FOLDER'] = os.path.join(os.path.dirname(__file__), 'uploads')
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB max file size

os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)

# Initialize models
multimodal_model = MultimodalMentalHealthModel()
explainer = ModelExplainer()

@app.route('/')
def index():
    """Main dashboard page"""
    return render_template('index.html')

@app.route('/analyze', methods=['POST'])
def analyze():
    """Analyze input data and return predictions"""
    try:
        # Get input data
        text = request.form.get('text', '')
        audio_file = request.files.get('audio')
        image_file = request.files.get('image')
        
        # Save uploaded files
        audio_path = None
        image_path = None
        
        if audio_file and audio_file.filename:
            audio_path = os.path.join(app.config['UPLOAD_FOLDER'], audio_file.filename)
            audio_file.save(audio_path)
        
        if image_file and image_file.filename:
            image_path = os.path.join(app.config['UPLOAD_FOLDER'], image_file.filename)
            image_file.save(image_path)
        
        # Get predictions
        results = multimodal_model.predict(
            text=text if text else None,
            audio_path=audio_path,
            image_path=image_path
        )
        
        # Get explanation
        explanation = multimodal_model.explain_prediction(
            text=text if text else None,
            audio_path=audio_path,
            image_path=image_path
        )
        
        # Determine alerts
        alerts = []
        if results['depression'] > DEPRESSION_THRESHOLD:
            alerts.append({
                'type': 'depression',
                'severity': 'high' if results['depression'] > 0.8 else 'medium',
                'message': f'High depression indicators detected ({results["depression"]:.1%})',
                'resources': HELP_RESOURCES.get('depression', [])
            })
        
        if results['anxiety'] > ANXIETY_THRESHOLD:
            alerts.append({
                'type': 'anxiety',
                'severity': 'high' if results['anxiety'] > 0.8 else 'medium',
                'message': f'High anxiety indicators detected ({results["anxiety"]:.1%})',
                'resources': HELP_RESOURCES.get('anxiety', [])
            })
        
        if results['stress'] > STRESS_THRESHOLD:
            alerts.append({
                'type': 'stress',
                'severity': 'high' if results['stress'] > 0.8 else 'medium',
                'message': f'High stress indicators detected ({results["stress"]:.1%})',
                'resources': HELP_RESOURCES.get('stress', [])
            })
        
        # Clean up uploaded files
        if audio_path and os.path.exists(audio_path):
            os.remove(audio_path)
        if image_path and os.path.exists(image_path):
            os.remove(image_path)
        
        return jsonify({
            'success': True,
            'results': results,
            'explanation': explanation,
            'alerts': alerts
        })
    
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@app.route('/resources')
def resources():
    """Get help resources"""
    return jsonify(HELP_RESOURCES)

@app.route('/health')
def health():
    """Health check endpoint"""
    return jsonify({'status': 'healthy'})

if __name__ == '__main__':
    # Load models
    print("Loading models...")
    multimodal_model.load_models()
    print("Models loaded successfully!")
    
    app.run(debug=True, host='0.0.0.0', port=5000)

