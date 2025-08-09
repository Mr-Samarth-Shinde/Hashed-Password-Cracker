from flask import Flask, render_template, request, jsonify
import hashlib
import os

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/test')
def test():
    return jsonify({'status': 'ok', 'message': 'Flask app is running!'})

@app.route('/health')
def health():
    return jsonify({'status': 'healthy', 'service': 'hashed-password-cracker'})

@app.route('/convert_hash', methods=['POST'])
def convert_hash():
    try:
        data = request.get_json()
        password = data.get('password', '')
        
        if not password:
            return jsonify({'error': 'Password is required'}), 400
        
        # Convert to SHA256 hash
        hash_object = hashlib.sha256(password.encode())
        hash_hex = hash_object.hexdigest()
        
        return jsonify({
            'password': password,
            'hash': hash_hex,
            'algorithm': 'SHA256'
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/crack_hash', methods=['POST'])
def crack_hash():
    try:
        data = request.get_json()
        hash_to_crack = data.get('hash', '').strip()
        wordlist_text = data.get('wordlist', '').strip()
        
        if not hash_to_crack:
            return jsonify({'error': 'Hash is required'}), 400
        
        if not wordlist_text:
            return jsonify({'error': 'Wordlist is required'}), 400
        
        # Split wordlist into words
        words = [word.strip() for word in wordlist_text.split('\n') if word.strip()]
        
        found_password = None
        attempts = 0
        
        for word in words:
            attempts += 1
            hashed = hashlib.sha256(word.encode()).hexdigest()
            
            if hashed == hash_to_crack:
                found_password = word
                break
        
        return jsonify({
            'found': found_password is not None,
            'password': found_password,
            'attempts': attempts,
            'hash': hash_to_crack
        })
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=int(os.environ.get('PORT', 5000)))

# For Render deployment - ensure app is accessible
app.debug = False

# Ensure the app is accessible
@app.errorhandler(404)
def not_found(error):
    return jsonify({'error': 'Route not found', 'available_routes': ['/', '/test', '/convert_hash', '/crack_hash']}), 404 