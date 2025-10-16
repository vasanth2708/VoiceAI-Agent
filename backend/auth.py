import json
import os
import hashlib
from datetime import datetime, timedelta
from typing import Optional
import secrets

# Simple file-based user storage
USERS_FILE = "users.json"
SESSIONS_FILE = "sessions.json"

class AuthManager:
    def __init__(self):
        self.users_file = USERS_FILE
        self.sessions_file = SESSIONS_FILE
        self._init_files()
    
    def _init_files(self):
        """Initialize storage files if they don't exist"""
        if not os.path.exists(self.users_file):
            with open(self.users_file, 'w') as f:
                json.dump({}, f)
        
        if not os.path.exists(self.sessions_file):
            with open(self.sessions_file, 'w') as f:
                json.dump({}, f)
    
    def _load_users(self):
        with open(self.users_file, 'r') as f:
            return json.load(f)
    
    def _save_users(self, users):
        with open(self.users_file, 'w') as f:
            json.dump(users, f, indent=2)
    
    def _load_sessions(self):
        with open(self.sessions_file, 'r') as f:
            return json.load(f)
    
    def _save_sessions(self, sessions):
        with open(self.sessions_file, 'w') as f:
            json.dump(sessions, f, indent=2)
    
    def _hash_password(self, password: str) -> str:
        return hashlib.sha256(password.encode()).hexdigest()
    
    def register(self, username: str, password: str) -> dict:
        """Register a new user"""
        users = self._load_users()
        
        if username in users:
            return {"success": False, "error": "Username already exists"}
        
        users[username] = {
            "password": self._hash_password(password),
            "created_at": datetime.now().isoformat(),
            "data_file": f"user_data_{username}.json"
        }
        
        self._save_users(users)
        
        # Create user data file
        user_data_file = f"user_data_{username}.json"
        with open(user_data_file, 'w') as f:
            json.dump({
                "username": username,
                "conversations": [],
                "total_sessions": 0
            }, f, indent=2)
        
        return {"success": True, "message": "User registered successfully"}
    
    def login(self, username: str, password: str) -> dict:
        """Login user and create session"""
        users = self._load_users()
        
        if username not in users:
            return {"success": False, "error": "Invalid username or password"}
        
        if users[username]["password"] != self._hash_password(password):
            return {"success": False, "error": "Invalid username or password"}
        
        # Create session token
        token = secrets.token_urlsafe(32)
        sessions = self._load_sessions()
        
        sessions[token] = {
            "username": username,
            "created_at": datetime.now().isoformat(),
            "expires_at": (datetime.now() + timedelta(days=7)).isoformat()
        }
        
        self._save_sessions(sessions)
        
        return {
            "success": True,
            "token": token,
            "username": username,
            "data_file": users[username]["data_file"]
        }
    
    def logout(self, token: str) -> dict:
        """Logout user and remove session"""
        sessions = self._load_sessions()
        
        if token in sessions:
            del sessions[token]
            self._save_sessions(sessions)
        
        return {"success": True, "message": "Logged out successfully"}
    
    def verify_token(self, token: str) -> Optional[dict]:
        """Verify session token and return user info"""
        sessions = self._load_sessions()
        
        if token not in sessions:
            return None
        
        session = sessions[token]
        expires_at = datetime.fromisoformat(session["expires_at"])
        
        if datetime.now() > expires_at:
            del sessions[token]
            self._save_sessions(sessions)
            return None
        
        users = self._load_users()
        username = session["username"]
        
        return {
            "username": username,
            "data_file": users[username]["data_file"]
        }

auth_manager = AuthManager()

