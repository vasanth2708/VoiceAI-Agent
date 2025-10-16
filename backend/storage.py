import json
import os
from datetime import datetime
from typing import List, Dict
import base64

class UserDataManager:
    """Manage user conversation data and audio storage"""
    
    def __init__(self, data_file: str):
        self.data_file = data_file
        self._init_file()
    
    def _init_file(self):
        if not os.path.exists(self.data_file):
            with open(self.data_file, 'w') as f:
                json.dump({
                    "conversations": [],
                    "total_sessions": 0
                }, f, indent=2)
    
    def _load_data(self):
        with open(self.data_file, 'r') as f:
            return json.load(f)
    
    def _save_data(self, data):
        with open(self.data_file, 'w') as f:
            json.dump(data, f, indent=2)
    
    def create_session(self) -> str:
        """Create a new conversation session"""
        data = self._load_data()
        session_id = f"session_{len(data['conversations']) + 1}_{datetime.now().strftime('%Y%m%d_%H%M%S')}"
        
        session = {
            "session_id": session_id,
            "created_at": datetime.now().isoformat(),
            "messages": [],
            "audio_files": []
        }
        
        data["conversations"].append(session)
        data["total_sessions"] = len(data["conversations"])
        self._save_data(data)
        
        return session_id
    
    def add_message(self, session_id: str, user_text: str, ai_response: str, audio_data: str = None):
        """Add a message exchange to the session"""
        data = self._load_data()
        
        for session in data["conversations"]:
            if session["session_id"] == session_id:
                message_entry = {
                    "timestamp": datetime.now().isoformat(),
                    "user_text": user_text,
                    "ai_response": ai_response
                }
                
                # Store audio data if provided
                if audio_data:
                    audio_filename = f"audio_{session_id}_{len(session['messages']) + 1}.json"
                    message_entry["audio_file"] = audio_filename
                    
                    # Save audio data separately to keep main file manageable
                    with open(audio_filename, 'w') as f:
                        json.dump({
                            "audio_data": audio_data,
                            "timestamp": datetime.now().isoformat()
                        }, f)
                    
                    session["audio_files"].append(audio_filename)
                
                session["messages"].append(message_entry)
                break
        
        self._save_data(data)
    
    def get_session_history(self, session_id: str) -> List[Dict]:
        """Get conversation history for a session"""
        data = self._load_data()
        
        for session in data["conversations"]:
            if session["session_id"] == session_id:
                return session["messages"]
        
        return []
    
    def get_all_sessions(self) -> List[Dict]:
        """Get all conversation sessions"""
        data = self._load_data()
        return [{
            "session_id": s["session_id"],
            "created_at": s["created_at"],
            "message_count": len(s["messages"])
        } for s in data["conversations"]]
    
    def get_conversation_history(self, session_id: str, max_messages: int = 10) -> List[Dict]:
        """Get formatted conversation history for AI context"""
        messages = self.get_session_history(session_id)
        history = []
        
        for msg in messages[-max_messages:]:
            history.append({"role": "user", "content": msg["user_text"]})
            history.append({"role": "assistant", "content": msg["ai_response"]})
        
        return history

