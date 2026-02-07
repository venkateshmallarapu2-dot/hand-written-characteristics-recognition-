"""
Quick test to verify server works
"""
from flask import Flask, send_from_directory, jsonify
from flask_cors import CORS

app = Flask(__name__, static_folder='frontend', static_url_path='')
CORS(app)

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
        'message': 'Character Recognition API',
        'model_loaded': False
    })

if __name__ == '__main__':
    print('✅ Test server starting...')
    print('🌐 Open: http://localhost:5000')
    app.run(debug=True, host='0.0.0.0', port=5000)
