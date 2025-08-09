# 🔐 Cyber Tools - Web Application

A professional web-based security toolkit that combines Hash Converter and Password Cracker functionality into a beautiful, responsive web interface.

## ✨ Features

- **🔄 Hash Converter**: Convert any text/password to SHA256 hash
- **🔓 Password Cracker**: Crack SHA256 hashes using custom wordlists
- **🎨 Modern UI**: Beautiful, responsive design with smooth animations
- **📱 Mobile Friendly**: Works perfectly on all devices
- **⚡ Fast Performance**: Optimized for quick hash operations

## 🚀 Quick Start

### Local Development

1. **Clone or download the project files**
2. **Install Python dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the application:**
   ```bash
   python app.py
   ```

4. **Open your browser and go to:** `http://localhost:5000`

### Deploy on Render

1. **Push your code to GitHub** (or use Render's direct deployment)

2. **Create a new Web Service on Render:**
   - Go to [render.com](https://render.com)
   - Click "New +" → "Web Service"
   - Connect your GitHub repository
   - Choose the repository with this code

3. **Configure the service:**
   - **Name**: `cyber-tools` (or your preferred name)
   - **Environment**: `Python 3`
   - **Build Command**: `pip install -r requirements.txt`
   - **Start Command**: `python app.py`
   - **Plan**: Choose your preferred plan (Free tier works fine)

4. **Environment Variables** (optional):
   - `PORT`: Render will set this automatically

5. **Click "Create Web Service"**

6. **Wait for deployment** - Render will automatically build and deploy your app

## 🏗️ Project Structure

```
Cyber/
├── app.py                 # Main Flask application
├── requirements.txt       # Python dependencies
├── templates/
│   └── index.html        # Web interface
├── README.md             # This file
└── ... (other files)
```

## 🔧 How It Works

### Hash Converter
- Takes any text input
- Converts it to SHA256 hash using Python's hashlib
- Returns the hash in hexadecimal format

### Password Cracker
- Accepts a SHA256 hash and a wordlist
- Tries each word in the wordlist
- Compares SHA256 hash of each word with the target hash
- Returns the password if found, or "not found" message

## 🛡️ Security Features

- Input validation and sanitization
- Error handling for malformed inputs
- Secure hash generation using SHA256
- No data storage or logging of sensitive information

## 🌐 API Endpoints

- `GET /` - Main web interface
- `POST /convert_hash` - Convert text to hash
- `POST /crack_hash` - Crack a hash using wordlist

## 📱 Browser Compatibility

- Chrome/Edge (recommended)
- Firefox
- Safari
- Mobile browsers

## 🚨 Important Notes

- **Educational Purpose**: This tool is designed for educational and legitimate security testing purposes only
- **No Storage**: The application does not store any passwords or hashes
- **Local Processing**: All operations happen in memory and are not logged
- **Rate Limiting**: Consider implementing rate limiting for production use

## 🐛 Troubleshooting

### Common Issues:

1. **Port already in use**: Change the port in `app.py` or kill the process using the port
2. **Dependencies not found**: Make sure you've run `pip install -r requirements.txt`
3. **Render deployment fails**: Check the build logs for specific error messages

### Local Testing:
```bash
# Test hash conversion
curl -X POST http://localhost:5000/convert_hash \
  -H "Content-Type: application/json" \
  -d '{"password": "test123"}'

# Test hash cracking
curl -X POST http://localhost:5000/crack_hash \
  -H "Content-Type: application/json" \
  -d '{"hash": "a665a45920422f9d417e4867efdc4fb8a04a1f3fff1fa07e998e86f7f7a27ae3", "wordlist": "test123\npassword\nadmin"}'
```

## 📄 License

This project is for educational purposes. Use responsibly and only on systems you own or have explicit permission to test.

## 🤝 Contributing

Feel free to submit issues, feature requests, or pull requests to improve this tool.

---

**Happy Hacking! 🔐💻** 