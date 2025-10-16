# 🎙️ Voice Agent - AI-Powered Voice Assistant

[![MIT License](https://img.shields.io/badge/License-MIT-green.svg)](https://choosealicense.com/licenses/mit/)
[![Python 3.12+](https://img.shields.io/badge/python-3.12+-blue.svg)](https://www.python.org/downloads/)
[![Vue 3](https://img.shields.io/badge/vue-3.x-brightgreen.svg)](https://vuejs.org/)

A beautiful, modern voice assistant application with real-time audio processing, AI-powered responses, and text-to-speech capabilities. Built with ChatGPT-style UI and dynamic voice activity detection.

<p align="center">
  <img src="https://img.shields.io/badge/AWS-Bedrock-orange" alt="AWS Bedrock">
  <img src="https://img.shields.io/badge/AWS-Polly-orange" alt="AWS Polly">
  <img src="https://img.shields.io/badge/Whisper-AI-blue" alt="Whisper AI">
</p>

## ✨ Features

- 🔐 **User Authentication** - Secure login/register system with session management
- 🎙️ **Dynamic Voice Recording** - Smart recording that stops when you're silent
- 📝 **Speech-to-Text** - Powered by Faster-Whisper for accurate transcription
- 🤖 **AI Responses** - AWS Bedrock (Claude) generates intelligent responses
- 🔊 **Text-to-Speech** - AWS Polly Neural voice for natural-sounding audio
- 💾 **JSON Data Storage** - All conversations and audio saved per user
- 💬 **Chat Interface** - Beautiful conversation history with smooth animations
- 🎨 **Modern UI** - Gradient backgrounds, glass morphism, and smooth transitions
- 📊 **Audio Visualizer** - Real-time visualization of your voice
- 🔄 **Session Management** - Multiple conversation sessions per user

## 🏗️ Tech Stack

### Backend
- Python 3.12
- FastAPI
- Faster-Whisper
- AWS Bedrock (Claude AI)
- AWS Polly (Text-to-Speech)
- Boto3

### Frontend
- Vue.js 3
- Vite
- Tailwind CSS
- Axios
- Web Audio API

## 🚀 Quick Start

### Prerequisites

- Python 3.12+
- Node.js 18+
- AWS Account with:
  - AWS Bedrock access (Claude)
  - AWS Polly access
- Microphone access in browser

### Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/YOUR_USERNAME/voice-agent.git
   cd voice-agent
   ```

2. **Configure AWS credentials**
   ```bash
   # Option 1: AWS CLI
   aws configure
   
   # Option 2: Environment variables
   cp .env.example .env
   # Edit .env with your AWS credentials
   ```

3. **Backend Setup**
   ```bash
   cd backend
   pip install -r requirements.txt
   python api.py
   ```
   Backend runs on `http://localhost:8000`

4. **Frontend Setup** (new terminal)
   ```bash
   cd frontend
   npm install
   npm run dev
   ```
   Frontend runs on `http://localhost:3000`

5. **Open your browser**
   - Navigate to `http://localhost:3000`
   - Register a new account
   - Allow microphone access
   - Start chatting! 🎤

## 🎯 Usage

### First Time Users:
1. Open your browser and navigate to `http://localhost:3000`
2. Click "Register" and create an account
3. Login with your credentials
4. Start chatting!

### Recording (Dynamic Mode):
1. Click the microphone button to start recording
2. Speak naturally - the system will:
   - Keep recording while you're speaking
   - Automatically stop after 2 seconds of silence
   - Stop at 30 seconds maximum
3. The app will:
   - Transcribe your speech
   - Generate an AI response
   - Play the response using text-to-speech
   - Save everything to your JSON data file
4. View the conversation history in the chat interface
5. Click "Clear" to start a new conversation session
6. Click "Logout" to end your session

## 🎨 Design Features

- **Login/Register UI** - Beautiful authentication interface
- **Gradient Background** - Beautiful purple gradient with smooth animations
- **Glass Morphism** - Frosted glass effect for modern UI elements
- **Audio Visualizer** - Real-time bars that react to your voice
- **Smooth Animations** - Bouncing loading indicators and pulse effects
- **Responsive Design** - Works perfectly on desktop and mobile
- **Status Indicators** - Clear visual feedback for recording, processing, and speaking states
- **User Display** - Shows current username and logout option

## 💾 Data Storage

All user data is stored in JSON files:

- `users.json` - User credentials and metadata
- `sessions.json` - Active session tokens
- `user_data_<username>.json` - Individual user conversation history
- `audio_session_*.json` - Audio recordings (base64 encoded)

Each conversation includes:
- User text input
- AI response
- Timestamp
- Audio data (optional)
- Session ID

## 📁 Project Structure

```
voice-agent/
├── backend/
│   ├── api.py                  # FastAPI server with all endpoints
│   ├── auth.py                 # User authentication system
│   ├── storage.py              # Data persistence manager
│   ├── requirements.txt        # Python dependencies
│   └── example_user_data.json  # Sample data structure
│
├── frontend/
│   ├── src/
│   │   ├── App.vue            # Main Vue component
│   │   ├── main.js            # App initialization
│   │   └── style.css          # Tailwind CSS
│   ├── index.html
│   ├── package.json
│   ├── vite.config.js
│   └── tailwind.config.js
│
├── .gitignore                  # Git ignore rules
├── .env.example                # Environment variables template
├── README.md                   # Main documentation
├── QUICKSTART.md               # Quick setup guide
├── CONTRIBUTING.md             # Contribution guidelines
├── LICENSE                     # MIT license
└── start.sh                    # Quick start script
```

## 🔧 Configuration

### Backend Settings
- **Model**: Faster-Whisper "small" model
- **Language**: English
- **Voice**: Joanna (Neural)
- **AI Model**: Claude 3 Haiku
- **Max Response**: 40 words
- **Password Hashing**: SHA-256
- **Session Expiry**: 7 days

### Frontend Settings
- **Recording**: Dynamic (stops on silence)
- **Silence Threshold**: 30 (audio level)
- **Silence Duration**: 2 seconds
- **Min Recording**: 1 second
- **Max Recording**: 30 seconds
- **Sample Rate**: 16000 Hz
- **Visualizer Bars**: 40

## 🌟 Key Components

### Audio Processing
- Web Audio API for recording
- PCM 16-bit conversion for Whisper
- Real-time frequency analysis for visualization

### AI Integration
- Conversation history tracking per session
- Context-aware responses
- Fallback error handling

### UI Components
- Message bubbles with avatars
- Recording countdown timer
- Status indicators
- Interactive controls

## 📝 API Endpoints

### Authentication
- `POST /register` - Register new user
- `POST /login` - User login (returns token)
- `POST /logout` - Logout user

### Session Management
- `POST /session/create` - Create new conversation session
- `GET /session/history` - Get all user sessions

### Voice Features
- `POST /transcribe` - Convert audio to text (requires auth)
- `POST /generate` - Generate AI response (requires auth)
- `POST /speak` - Convert text to speech (requires auth)
- `GET /` - Health check

## 🎥 Demo

The interface features:
- Purple gradient background with smooth animations
- Glass-effect chat container
- Real-time audio visualization bars
- Beautiful message bubbles for user and AI
- Animated loading indicators
- Smooth transitions and hover effects

## 🔒 Security Notes

- AWS credentials should be properly configured
- Consider adding authentication for production
- Implement rate limiting for API calls
- Sanitize user inputs

## 🚀 Production Build

To build the frontend for production:

```bash
cd frontend
npm run build
```

This creates an optimized build in the `dist/` directory.

## 📄 License

MIT

## 🤝 Contributing

Contributions are welcome! Please read our [Contributing Guide](CONTRIBUTING.md) for details on:
- Code of conduct
- Development workflow
- Commit message guidelines
- Pull request process

## 🐛 Bug Reports & Feature Requests

- **Bug Reports**: [Open an issue](https://github.com/YOUR_USERNAME/voice-agent/issues)
- **Feature Requests**: [Start a discussion](https://github.com/YOUR_USERNAME/voice-agent/discussions)

## 📜 Documentation

- [Quick Start Guide](QUICKSTART.md) - Get up and running in 5 minutes
- [Project Structure](PROJECT_STRUCTURE.md) - Detailed file organization
- [Contributing Guide](CONTRIBUTING.md) - How to contribute to this project

## 🙏 Acknowledgments

- [Faster-Whisper](https://github.com/guillaumekln/faster-whisper) - Speech recognition
- [AWS Bedrock](https://aws.amazon.com/bedrock/) - AI responses
- [AWS Polly](https://aws.amazon.com/polly/) - Text-to-speech
- [Vue.js](https://vuejs.org/) - Frontend framework
- [FastAPI](https://fastapi.tiangolo.com/) - Backend framework
- [Tailwind CSS](https://tailwindcss.com/) - UI styling

## ⭐ Show Your Support

If you find this project useful, please consider giving it a star! ⭐

---

**Built with ❤️ using Vue.js, FastAPI, and AWS Services**

For questions or support, open an issue or start a discussion!

