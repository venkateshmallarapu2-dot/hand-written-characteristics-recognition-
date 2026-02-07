"""
Simple Demo Server - No Debug Mode
"""

from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
import random

app = Flask(__name__, static_folder='../frontend', static_url_path='')
CORS(app)

# Character mapping
CHAR_MAP = [str(i) for i in range(10)] + [chr(i) for i in range(65, 91)] + [chr(i) for i in range(97, 123)]

def get_character_characteristics(char):
    """Get characteristics of the predicted character"""
    characteristics = {'type': 'unknown', 'case': None, 'category': 'symbol'}
    
    if char.isdigit():
        characteristics.update({'type': 'digit', 'category': 'numeric', 'value': int(char)})
    elif char.isalpha():
        characteristics.update({'type': 'letter', 'category': 'alphabetic'})
        if char.isupper():
            characteristics.update({'case': 'uppercase', 'position': ord(char) - ord('A') + 1})
        else:
            characteristics.update({'case': 'lowercase', 'position': ord(char) - ord('a') + 1})
    
    return characteristics

@app.route('/')
def home():
    return send_from_directory(app.static_folder, 'index.html')

@app.route('/login')
def login_page():
    return send_from_directory(app.static_folder, 'login.html')

@app.route('/signup')
def signup_page():
    return send_from_directory(app.static_folder, 'signup.html')

@app.route('/api')
def api_status():
    return jsonify({
        'status': 'running',
        'message': 'Character Recognition API (Demo Mode - WORKING!)',
        'model_loaded': True,
        'demo_mode': True,
        'backend': 'demo_server.py'
    })

@app.route('/predict', methods=['POST'])
def predict():
    try:
        data = request.get_json()
        if not data or not data.get('image'):
            return jsonify({'error': 'No image data provided'}), 400
        
        # Generate random predictions
        top_5_indices = random.sample(range(len(CHAR_MAP)), 5)
        confidence = random.uniform(0.75, 0.98)
        
        top_5_predictions = []
        for i, idx in enumerate(top_5_indices):
            char = CHAR_MAP[idx]
            conf = confidence if i == 0 else random.uniform(0.05, confidence - 0.1)
            top_5_predictions.append({
                'character': char,
                'confidence': float(conf),
                'characteristics': get_character_characteristics(char)
            })
        
        top_5_predictions.sort(key=lambda x: x['confidence'], reverse=True)
        
        return jsonify({
            'prediction': top_5_predictions[0]['character'],
            'confidence': top_5_predictions[0]['confidence'],
            'characteristics': top_5_predictions[0]['characteristics'],
            'top_5': top_5_predictions,
            'demo_mode': True,
            'total_classes': len(CHAR_MAP)
        })
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/health')
def health():
    return jsonify({'status': 'healthy', 'model_loaded': True, 'demo_mode': True})

if __name__ == '__main__':
    print('\n' + '='*60)
    print('🚀 DEMO SERVER STARTING')
    print('='*60)
    print('✅ No TensorFlow needed')
    print('✅ Random predictions (for testing)')
    print('🌐 URL: http://localhost:5000')
    print('='*60 + '\n')
    app.run(host='0.0.0.0', port=5000, debug=False)
