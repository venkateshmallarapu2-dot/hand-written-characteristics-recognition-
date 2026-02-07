"""
Phase 7: Backend Development
Flask API for character recognition
"""

from flask import Flask, request, jsonify, send_from_directory, redirect
from flask_cors import CORS
import numpy as np
import cv2
import base64
from io import BytesIO
from PIL import Image
import os

app = Flask(__name__, static_folder='../frontend', static_url_path='')
CORS(app)

# Load trained model
MODEL_PATH = '../models/character_recognition_model.h5'
model = None

def load_model():
    global model
    try:
        from tensorflow import keras
        if os.path.exists(MODEL_PATH):
            model = keras.models.load_model(MODEL_PATH)
            print('✅ Model loaded successfully!')
        else:
            print(f'⚠️  Model not found at {MODEL_PATH}')
            print('📝 Please train the model first using notebooks/train_model.ipynb')
    except Exception as e:
        print(f'❌ Error loading model: {e}')

# Character mapping for EMNIST byclass
def get_character_mapping():
    """Map class indices to actual characters"""
    chars = []
    # Digits 0-9
    chars.extend([str(i) for i in range(10)])
    # Uppercase A-Z
    chars.extend([chr(i) for i in range(65, 91)])
    # Lowercase a-z
    chars.extend([chr(i) for i in range(97, 123)])
    return chars

CHAR_MAP = get_character_mapping()

def preprocess_image(image_data):
    """
    Preprocess canvas image for model prediction
    """
    # Decode base64 image
    image_data = image_data.split(',')[1]
    image_bytes = base64.b64decode(image_data)
    image = Image.open(BytesIO(image_bytes)).convert('L')
    
    # Resize to 28x28
    image = image.resize((28, 28), Image.Resampling.LANCZOS)
    
    # Convert to numpy array
    img_array = np.array(image)
    
    # Invert colors (EMNIST has white on black)
    img_array = 255 - img_array
    
    # Normalize
    img_array = img_array.astype('float32') / 255.0
    
    # Reshape for model
    img_array = img_array.reshape(1, 28, 28, 1)
    
    return img_array

@app.route('/')
def home():
    """Serve the main app directly (no login required)"""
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
        'message': 'Character Recognition API',
        'model_loaded': model is not None
    })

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

@app.route('/predict', methods=['POST'])
def predict():
    """
    Predict character from drawn image with detailed characteristics
    """
    try:
        if model is None:
            return jsonify({
                'error': 'Model not loaded. Please train the model first.',
                'help': 'Run: python train_simple.py'
            }), 500
        
        data = request.get_json()
        image_data = data.get('image')
        
        if not image_data:
            return jsonify({'error': 'No image data provided'}), 400
        
        # Preprocess image
        processed_image = preprocess_image(image_data)
        
        # Make prediction
        predictions = model.predict(processed_image, verbose=0)
        predicted_class = np.argmax(predictions[0])
        confidence = float(predictions[0][predicted_class])
        predicted_char = CHAR_MAP[predicted_class]
        
        # Get top 5 predictions
        top_5_indices = np.argsort(predictions[0])[-5:][::-1]
        top_5_predictions = [
            {
                'character': CHAR_MAP[idx],
                'confidence': float(predictions[0][idx]),
                'characteristics': get_character_characteristics(CHAR_MAP[idx])
            }
            for idx in top_5_indices
        ]
        
        # Get characteristics of predicted character
        characteristics = get_character_characteristics(predicted_char)
        
        return jsonify({
            'prediction': predicted_char,
            'confidence': confidence,
            'characteristics': characteristics,
            'top_5': top_5_predictions,
            'total_classes': len(CHAR_MAP)
        })
    
    except Exception as e:
        return jsonify({
            'error': str(e),
            'help': 'Make sure the model is trained and loaded correctly'
        }), 500

@app.route('/health', methods=['GET'])
def health():
    """Health check endpoint"""
    return jsonify({
        'status': 'healthy',
        'model_loaded': model is not None
    })

if __name__ == '__main__':
    print('🚀 Starting Flask server...')
    load_model()
    print('🌐 API available at http://localhost:5000')
    print('📊 Open frontend/index.html in your browser')
    print('⏹️  Press CTRL+C to stop')
    app.run(debug=True, host='0.0.0.0', port=5000)
