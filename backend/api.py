from fastapi import FastAPI, WebSocket, UploadFile, File, Header, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import StreamingResponse
import json
import boto3
from faster_whisper import WhisperModel
import numpy as np
from io import BytesIO
import base64
from pydantic import BaseModel
from typing import Optional
from auth import auth_manager
from storage import UserDataManager

app = FastAPI()

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize
bedrock_runtime = boto3.client('bedrock-runtime', region_name='us-east-1')
polly_client = boto3.client('polly', region_name='us-east-1')
whisper_model = WhisperModel("small", device="cpu", compute_type="int8")

# User data managers (cached per user)
user_managers = {}

class AudioRequest(BaseModel):
    audio_data: str  # base64 encoded
    session_id: str

class TextRequest(BaseModel):
    text: str
    session_id: str

class LoginRequest(BaseModel):
    username: str
    password: str

class RegisterRequest(BaseModel):
    username: str
    password: str

class SessionRequest(BaseModel):
    pass

def get_user_from_token(authorization: Optional[str]) -> dict:
    """Verify auth token and return user info"""
    if not authorization or not authorization.startswith("Bearer "):
        raise HTTPException(status_code=401, detail="Not authenticated")
    
    token = authorization.replace("Bearer ", "")
    user = auth_manager.verify_token(token)
    
    if not user:
        raise HTTPException(status_code=401, detail="Invalid or expired token")
    
    return user

def get_user_manager(username: str, data_file: str) -> UserDataManager:
    """Get or create user data manager"""
    if username not in user_managers:
        user_managers[username] = UserDataManager(data_file)
    return user_managers[username]

@app.post("/register")
async def register(request: RegisterRequest):
    """Register a new user"""
    return auth_manager.register(request.username, request.password)

@app.post("/login")
async def login(request: LoginRequest):
    """Login user"""
    return auth_manager.login(request.username, request.password)

@app.post("/logout")
async def logout(authorization: Optional[str] = Header(None)):
    """Logout user"""
    if not authorization or not authorization.startswith("Bearer "):
        return {"success": True, "message": "No active session"}
    
    token = authorization.replace("Bearer ", "")
    return auth_manager.logout(token)

@app.post("/session/create")
async def create_session(authorization: Optional[str] = Header(None)):
    """Create a new conversation session"""
    user = get_user_from_token(authorization)
    manager = get_user_manager(user["username"], user["data_file"])
    session_id = manager.create_session()
    return {"success": True, "session_id": session_id}

@app.get("/session/history")
async def get_sessions(authorization: Optional[str] = Header(None)):
    """Get all user sessions"""
    user = get_user_from_token(authorization)
    manager = get_user_manager(user["username"], user["data_file"])
    sessions = manager.get_all_sessions()
    return {"success": True, "sessions": sessions}

@app.post("/transcribe")
async def transcribe_audio(request: AudioRequest, authorization: Optional[str] = Header(None)):
    """Transcribe audio to text"""
    try:
        # Decode base64 audio
        audio_bytes = base64.b64decode(request.audio_data)
        audio_np = np.frombuffer(audio_bytes, dtype=np.int16).astype(np.float32) / 32768.0
        
        # Transcribe
        segments, _ = whisper_model.transcribe(
            audio_np,
            language="en",
            vad_filter=True,
            vad_parameters=dict(min_silence_duration_ms=500)
        )
        
        text = " ".join([segment.text for segment in segments]).strip()
        
        return {"text": text, "success": True}
    except Exception as e:
        return {"text": "", "success": False, "error": str(e)}

@app.post("/generate")
async def generate_response(request: TextRequest, authorization: Optional[str] = Header(None)):
    """Generate AI response"""
    try:
        user = get_user_from_token(authorization)
        manager = get_user_manager(user["username"], user["data_file"])
        
        # Get conversation history from storage
        conversation_history = manager.get_conversation_history(request.session_id)
        
        messages = conversation_history + [
            {"role": "user", "content": request.text}
        ]
        
        prompt = {
            "anthropic_version": "bedrock-2023-05-31",
            "max_tokens": 200,
            "messages": messages,
            "temperature": 0.7,
            "system": "You are a helpful phone customer service agent. Keep responses conversational and under 40 words."
        }
        
        response = bedrock_runtime.invoke_model(
            modelId='anthropic.claude-3-haiku-20240307-v1:0',
            body=json.dumps(prompt)
        )
        
        response_body = json.loads(response['body'].read())
        ai_response = response_body['content'][0]['text']
        
        # Save to user's data file
        manager.add_message(request.session_id, request.text, ai_response)
        
        return {"response": ai_response, "success": True}
    except Exception as e:
        return {"response": "Sorry, could you repeat that?", "success": False, "error": str(e)}

@app.post("/speak")
async def text_to_speech(request: TextRequest, authorization: Optional[str] = Header(None)):
    """Convert text to speech"""
    try:
        response = polly_client.synthesize_speech(
            Text=request.text,
            OutputFormat='mp3',
            VoiceId='Joanna',
            Engine='neural'
        )
        
        audio_stream = BytesIO(response['AudioStream'].read())
        
        return StreamingResponse(audio_stream, media_type="audio/mpeg")
    except Exception as e:
        # Fallback to standard
        try:
            response = polly_client.synthesize_speech(
                Text=request.text,
                OutputFormat='mp3',
                VoiceId='Joanna',
                Engine='standard'
            )
            audio_stream = BytesIO(response['AudioStream'].read())
            return StreamingResponse(audio_stream, media_type="audio/mpeg")
        except Exception as e2:
            return {"success": False, "error": str(e2)}

@app.get("/")
async def root():
    return {"message": "Voice Agent API", "status": "running"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)

