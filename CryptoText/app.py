from flask import Flask, render_template, request, jsonify
import base64
import re
from typing import Dict, Any

app = Flask(__name__)

def caesar_cipher(text: str, shift: int, decrypt: bool = False) -> str:
    """Caesar cipher implementation"""
    full_shift = -shift if decrypt else shift
    return ''.join(
        chr(ord(char) + full_shift) for char in text
    )

def rot13(text: str) -> str:
    """ROT13 implementation for Latin alphabet"""
    def rot13_char(char):
        if 'a' <= char <= 'z':
            return chr((ord(char) - ord('a') + 13) % 26 + ord('a'))
        elif 'A' <= char <= 'Z':
            return chr((ord(char) - ord('A') + 13) % 26 + ord('A'))
        return char
    
    return ''.join(rot13_char(char) for char in text)

def encrypt_text(text: str, algorithm: str, shift: int = 3) -> Dict[str, Any]:
    """Encrypt text using specified algorithm"""
    try:
        if not text:
            return {'error': 'Text cannot be empty'}
            
        if algorithm == 'base64':
            encrypted = base64.b64encode(text.encode('utf-8')).decode('utf-8')
        elif algorithm == 'rot13':
            encrypted = rot13(text)
        elif algorithm == 'caesar':
            if shift < 1 or shift > 25:
                return {'error': 'Shift must be between 1 and 25'}
            encrypted = caesar_cipher(text, shift)
        else:
            return {'error': 'Invalid encryption algorithm'}
        
        return {'result': encrypted, 'error': None}
    except UnicodeEncodeError:
        return {'error': 'Text contains invalid characters'}
    except Exception as e:
        return {'error': f'Encryption failed: {str(e)}'}

def decrypt_text(text: str, algorithm: str, shift: int = 3) -> Dict[str, Any]:
    """Decrypt text using specified algorithm"""
    try:
        if not text:
            return {'error': 'Text cannot be empty'}
            
        if algorithm == 'base64':
            decrypted = base64.b64decode(text.encode('utf-8')).decode('utf-8')
        elif algorithm == 'rot13':
            decrypted = rot13(text)  # ROT13 is symmetric
        elif algorithm == 'caesar':
            if shift < 1 or shift > 25:
                return {'error': 'Shift must be between 1 and 25'}
            decrypted = caesar_cipher(text, shift, decrypt=True)
        else:
            return {'error': 'Invalid decryption algorithm'}
        
        return {'result': decrypted, 'error': None}
    except base64.binascii.Error:
        return {'error': 'Invalid Base64 format'}
    except UnicodeDecodeError:
        return {'error': 'Text contains invalid characters'}
    except Exception as e:
        return {'error': f'Decryption failed: {str(e)}'}

@app.route('/')
def index():
    """Main page"""
    return render_template('index.html')

@app.route('/encrypt', methods=['POST'])
def encrypt():
    """Encrypt endpoint"""
    try:
        data = request.get_json()
        if not data:
            return jsonify({'error': 'No data provided'})
            
        text = data.get('text', '').strip()
        algorithm = data.get('algorithm', 'base64')
        
        # Safe shift parsing
        try:
            shift = int(data.get('shift', 3))
            if shift < 1 or shift > 25:
                shift = 3
        except (ValueError, TypeError):
            shift = 3
        
        if not text:
            return jsonify({'error': 'Please provide text to encrypt'})
        
        result = encrypt_text(text, algorithm, shift)
        return jsonify(result)
    except Exception as e:
        return jsonify({'error': f'Server error: {str(e)}'})

@app.route('/decrypt', methods=['POST'])
def decrypt():
    """Decrypt endpoint"""
    try:
        data = request.get_json()
        if not data:
            return jsonify({'error': 'No data provided'})
            
        text = data.get('text', '').strip()
        algorithm = data.get('algorithm', 'base64')
        
        # Safe shift parsing
        try:
            shift = int(data.get('shift', 3))
            if shift < 1 or shift > 25:
                shift = 3
        except (ValueError, TypeError):
            shift = 3
        
        if not text:
            return jsonify({'error': 'Please provide text to decrypt'})
        
        result = decrypt_text(text, algorithm, shift)
        return jsonify(result)
    except Exception as e:
        return jsonify({'error': f'Server error: {str(e)}'})

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
