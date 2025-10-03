# CryptoText - Python Flask Version

A secure text encryption and decryption web application built with Python Flask. This application provides three different encryption algorithms: Base64, ROT13, and Caesar Cipher.

## Features

- **Multiple Encryption Algorithms**:
  - Base64 encoding/decoding
  - ROT13 cipher (symmetric)
  - Caesar cipher with customizable shift value

- **Modern Web Interface**:
  - Responsive design that works on desktop and mobile
  - Dark theme with glass morphism effects
  - Animated background and smooth transitions
  - Real-time form validation

- **User-Friendly Features**:
  - Tab-based interface for encrypt/decrypt operations
  - Copy to clipboard functionality
  - Toast notifications for user feedback
  - Clear/reset functionality

## Installation

### Prerequisites
- Python 3.7 or higher must be installed on your system
- If Python is not installed, download it from: https://www.python.org/downloads/

### Quick Start (Windows)

**Option 1 - Standard Installation:**
1. **Double-click `install.bat`** to install dependencies
2. **Double-click `run.bat`** to start the application
3. **Open your browser** and navigate to: http://localhost:5000

**Option 2 - Alternative Installation (if Option 1 fails):**
1. **Double-click `install_alternative.bat`** to install dependencies
2. **Double-click `run_alternative.bat`** to start the application
3. **Open your browser** and navigate to: http://localhost:5000

**If Python is not installed:**
- See `INSTALL_PYTHON.md` for detailed Python installation instructions
- Download Python from: https://www.python.org/downloads/
- Make sure to check "Add Python to PATH" during installation

### Manual Installation
1. **Clone or download the project files**

2. **Install Python dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the application**:
   ```bash
   python app.py
   ```

4. **Open your browser** and navigate to:
   ```
   http://localhost:5000
   ```

## Usage

### Encryption
1. Select the "Encrypt" tab
2. Choose your preferred algorithm:
   - **Base64**: Simple encoding, good for basic obfuscation
   - **ROT13**: Classic cipher that shifts letters by 13 positions
   - **Caesar Cipher**: Customizable shift value (1-25)
3. Enter your text in the input field
4. Click "Encrypt Text" to process
5. Copy the result using the copy button

### Decryption
1. Select the "Decrypt" tab
2. Choose the same algorithm used for encryption
3. If using Caesar Cipher, enter the same shift value
4. Paste the encrypted text
5. Click "Decrypt Text" to reveal the original message

## API Endpoints

The application provides REST API endpoints for programmatic access:

### POST /encrypt
Encrypt text using the specified algorithm.

**Request Body**:
```json
{
    "text": "Your message here",
    "algorithm": "base64|rot13|caesar",
    "shift": 3
}
```

**Response**:
```json
{
    "result": "Encrypted text",
    "error": null
}
```

### POST /decrypt
Decrypt text using the specified algorithm.

**Request Body**:
```json
{
    "text": "Encrypted text",
    "algorithm": "base64|rot13|caesar", 
    "shift": 3
}
```

**Response**:
```json
{
    "result": "Decrypted text",
    "error": null
}
```

## Security Notes

- **Base64** is encoding, not encryption - it's easily reversible
- **ROT13** is a simple substitution cipher - not secure for sensitive data
- **Caesar Cipher** is a basic cipher - easily broken with frequency analysis
- These algorithms are suitable for educational purposes and basic obfuscation only
- For real security, use proper encryption algorithms like AES

## Technical Details

- **Backend**: Python Flask
- **Frontend**: HTML5, CSS3, JavaScript (Vanilla)
- **Styling**: Tailwind CSS
- **Icons**: Font Awesome
- **Port**: 5000 (configurable in app.py)

## File Structure

```
CryptoText/
├── app.py                 # Main Flask application
├── test_app.py           # Test suite
├── requirements.txt       # Python dependencies
├── README.md             # This file
├── INSTALL_PYTHON.md     # Python installation guide
├── .gitignore            # Git ignore file
├── install.bat           # Windows installation script
├── install_alternative.bat # Alternative installation script
├── run.bat               # Windows run script
├── run_alternative.bat   # Alternative run script
├── templates/
│   └── index.html        # Main HTML template
└── static/               # Static files (if needed)
```

## Testing

The application includes a comprehensive test suite. To run tests:

```bash
python test_app.py
```

The test suite covers:
- Caesar cipher encryption/decryption
- ROT13 encryption/decryption  
- Base64 encoding/decoding
- Error handling for invalid inputs
- Round-trip testing (encrypt then decrypt)

## Development

To run in development mode with auto-reload:

```bash
export FLASK_ENV=development
python app.py
```

Or modify the `app.run()` call in `app.py` to include `debug=True`.

## License

This project is for educational purposes. Feel free to use and modify as needed.