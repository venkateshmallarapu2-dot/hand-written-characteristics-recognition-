"""
Backend without TensorFlow - For testing the interface
"""

from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
import random

app = Flask(__name__, static_folder='../frontend', static_url_path='')
CORS(app)

# Character mapping for demo
CHAR_MAP = []
# Digits 0-9
CHAR_MAP.extend([str(i) for i in range(10)])
# Uppercase A-Z
CHAR_MAP.extend([chr(i) for i in range(65, 91)])
# Lowercase a-z
CHAR_MAP.extend([chr(i) for i in range(97, 123)])

def get_character_characteristics(char):
    """Get characteristics of the predicted character"""
    characteristics = {
        'type': 'unknown',
        'case': None,
        'category': 'symbol'
    }
    
    if char.isdigit():
        characteristics['type'] = 'digit'
        characteristics['category'] = 'numeric'
        characteristics['value'] = int(char)
    elif char.isalpha():
        characteristics['type'] = 'letter'
        characteristics['category'] = 'alphabetic'
        if char.isupper():
            characteristics['case'] = 'uppercase'
            characteristics['position'] = ord(char) - ord('A') + 1
        else:
            characteristics['case'] = 'lowercase'
            characteristics['position'] = ord(char) - ord('a') + 1
    
    return characteristics

@app.route('/')
def home():
    """Serve the main app directly"""
    return send_from_directory(app.static_folder, 'index.html')

@app.route('/login')
def login_page():
    """Serve the login page"""
    return send_from_directory(app.static_folder, 'login.html')

@app.route('/api')
def api_status():
    """API status endpoint"""
    return jsonify({
        'status': 'running',
        'message': 'Character Recognition API (Demo Mode)',
        'model_loaded': True,
        'demo_mode': True,
        'backend': 'app_no_tensorflow.py',
        'version': '2.0'
    })

@app.route('/predict', methods=['POST'])
def predict():
    """
    Demo prediction - returns random results with characteristics
    """
    try:
        data = request.get_json()
        image_data = data.get('image')
        
        if not image_data:
            return jsonify({'error': 'No image data provided'}), 400
        
        # Generate random demo prediction
        predicted_idx = random.randint(0, len(CHAR_MAP) - 1)
        predicted_char = CHAR_MAP[predicted_idx]
        
        # Generate random confidence
        confidence = random.uniform(0.75, 0.98)
        
        # Generate top 5 random predictions
        top_5_indices = random.sample(range(len(CHAR_MAP)), 5)
        top_5_predictions = []
        
        for i, idx in enumerate(top_5_indices):
            conf = confidence if i == 0 else random.uniform(0.05, confidence - 0.1)
            char = CHAR_MAP[idx]
            top_5_predictions.append({
                'character': char,
                'confidence': float(conf),
                'characteristics': get_character_characteristics(char)
            })
        
        # Sort by confidence
        top_5_predictions.sort(key=lambda x: x['confidence'], reverse=True)
        
        # Get characteristics of predicted character
        characteristics = get_character_characteristics(top_5_predictions[0]['character'])
        
        return jsonify({
            'prediction': top_5_predictions[0]['character'],
            'confidence': top_5_predictions[0]['confidence'],
            'characteristics': characteristics,
            'top_5': top_5_predictions,
            'demo_mode': True,
            'total_classes': len(CHAR_MAP)
        })
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/health', methods=['GET'])
def health():
    """Health check endpoint"""
    return jsonify({
        'status': 'healthy',
        'model_loaded': True,
        'demo_mode': True
    })

if __name__ == '__main__':
    print('🚀 Starting Flask server (DEMO MODE)...')
    print('⚠️  Using random predictions (no TensorFlow needed)')
    print('🌐 API available at http://localhost:5000')
    print('📊 Open http://localhost:5000 in your browser')
    print('⏹️  Press CTRL+C to stop')
    print('')
    print('✅ This version works WITHOUT TensorFlow!')
    print('✅ You can test the interface and drawing')
    print('⚠️  Predictions are random (for demo only)')
    print('')
    app.run(debug=True, host='0.0.0.0', port=5000)
