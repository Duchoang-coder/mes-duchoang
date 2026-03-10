"""MES Messenger Server Module"""
import socket
import threading
import json
from typing import Dict, List, Optional, Tuple
from datetime import datetime
import sys
import os

# Add parent directory to path for imports
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from utils.auth import hash_password, verify_password
from utils.network import send_message, receive_message, NetworkMessage


class User:
    """Represents a connected user"""
    
    def __init__(self, username: str, socket_obj: socket.socket, address: Tuple):
        self.username = username
        self.socket = socket_obj
        self.address = address
        self.connected_at = datetime.now()
    
    def __repr__(self):
        return f"User({self.username}, {self.address})"


class MessengerServer:
    """Main Messenger Server Class"""
    
    def __init__(self, host: str = '0.0.0.0', port: int = 5555, password: str = 'password'):
        self.host = host
        self.port = port
        self.password_hash = hash_password(password)
        self.server_socket = None
        self.users: Dict[str, User] = {}
        self.message_history: List[Dict] = []
        self.running = False
        self.lock = threading.Lock()
        self.max_history = 100
        
    def start(self):
        """Start the server"""
        try:
            self.server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            self.server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
            self.server_socket.bind((self.host, self.port))
            self.server_socket.listen(5)
            self.running = True
            
            print(f"[SERVER] Started on {self.host}:{self.port}")
            
            # Accept connections in a thread
            accept_thread = threading.Thread(target=self._accept_connections, daemon=True)
            accept_thread.start()
            
            # Keep server running
            while self.running:
                try:
                    threading.Event().wait(1)
                except KeyboardInterrupt:
                    self.stop()
                    
        except Exception as e:
            print(f"[ERROR] Failed to start server: {e}")
            self.running = False
    
    def _accept_connections(self):
        """Accept incoming client connections"""
        while self.running:
            try:
                client_socket, address = self.server_socket.accept()
                print(f"[CONNECTION] New connection from {address}")
                
                # Handle connection in a new thread
                client_thread = threading.Thread(
                    target=self._handle_client,
                    args=(client_socket, address),
                    daemon=True
                )
                client_thread.start()
                
            except Exception as e:
                if self.running:
                    print(f"[ERROR] Accept error: {e}")
    
    def _handle_client(self, client_socket: socket.socket, address: Tuple):
        """Handle a client connection"""
        user = None
        
        try:
            # First message must be authentication
            msg_type, data = receive_message(client_socket) or (None, {})
            
            if msg_type != NetworkMessage.MSG_TYPES['AUTH']:
                send_message(client_socket, NetworkMessage.MSG_TYPES['ERROR'], 
                           {'message': 'First message must be authentication'})
                client_socket.close()
                return
            
            username = data.get('username', 'Unknown')
            password = data.get('password', '')
            
            # Verify password
            if not verify_password(password, self.password_hash):
                send_message(client_socket, NetworkMessage.MSG_TYPES['AUTH_RESPONSE'],
                           {'success': False, 'message': 'Invalid password'})
                print(f"[AUTH FAILED] {address} - Invalid password")
                client_socket.close()
                return
            
            # Auth successful
            with self.lock:
                # Check if username already exists
                if username in self.users:
                    send_message(client_socket, NetworkMessage.MSG_TYPES['AUTH_RESPONSE'],
                               {'success': False, 'message': 'Username already taken'})
                    client_socket.close()
                    return
                
                user = User(username, client_socket, address)
                self.users[username] = user
            
            # Send success response
            send_message(client_socket, NetworkMessage.MSG_TYPES['AUTH_RESPONSE'],
                       {'success': True, 'message': f'Welcome {username}!'})
            
            print(f"[AUTHENTICATED] {username} from {address}")
            
            # Send user list to new user
            self._send_user_list(user)
            
            # Notify others about new user
            self._broadcast_message(None,
                                  f'{username} joined the chat',
                                  'SYSTEM')
            
            # Handle client messages
            self._receive_messages(user)
            
        except Exception as e:
            print(f"[ERROR] Client handler error: {e}")
        finally:
            if user:
                with self.lock:
                    if user.username in self.users:
                        del self.users[user.username]
                        print(f"[DISCONNECTED] {user.username}")
                        self._broadcast_message(None,
                                              f'{user.username} left the chat',
                                              'SYSTEM')
            
            try:
                client_socket.close()
            except:
                pass
    
    def _receive_messages(self, user: User):
        """Receive messages from a client"""
        while self.running and user.username in self.users:
            try:
                result = receive_message(user.socket)
                if result is None:
                    break
                
                msg_type, data = result
                
                if msg_type == NetworkMessage.MSG_TYPES['MESSAGE']:
                    message_text = data.get('message', '')
                    if message_text:
                        self._broadcast_message(user, message_text)
                
                elif msg_type == NetworkMessage.MSG_TYPES['DISCONNECT']:
                    break
                    
            except Exception as e:
                print(f"[ERROR] Message receive error from {user.username}: {e}")
                break
    
    def _broadcast_message(self, sender: Optional[User], message: str, sender_name: str = None):
        """Broadcast a message to all connected users"""
        if sender_name is None:
            sender_name = sender.username if sender else 'SYSTEM'
        
        timestamp = datetime.now().strftime('%H:%M:%S')
        msg_data = {
            'sender': sender_name,
            'message': message,
            'timestamp': timestamp
        }
        
        # Store in history
        with self.lock:
            self.message_history.append(msg_data)
            if len(self.message_history) > self.max_history:
                self.message_history.pop(0)
        
        # Send to all connected users
        with self.lock:
            users_to_remove = []
            for username, user in self.users.items():
                try:
                    send_message(user.socket, NetworkMessage.MSG_TYPES['MESSAGE'],
                               msg_data)
                except Exception as e:
                    print(f"[WARNING] Failed to send message to {username}: {e}")
                    users_to_remove.append(username)
            
            # Remove disconnected users
            for username in users_to_remove:
                if username in self.users:
                    del self.users[username]
    
    def _send_user_list(self, user: User):
        """Send list of connected users to a client"""
        with self.lock:
            user_list = list(self.users.keys())
        
        try:
            send_message(user.socket, NetworkMessage.MSG_TYPES['USER_LIST'],
                       {'users': user_list})
        except Exception as e:
            print(f"[ERROR] Failed to send user list: {e}")
    
    def get_connected_users(self) -> List[str]:
        """Get list of connected usernames"""
        with self.lock:
            return list(self.users.keys())
    
    def get_message_history(self) -> List[Dict]:
        """Get message history"""
        with self.lock:
            return self.message_history.copy()
    
    def stop(self):
        """Stop the server"""
        print("\n[SERVER] Shutting down...")
        self.running = False
        
        with self.lock:
            # Close all client connections
            for user in self.users.values():
                try:
                    send_message(user.socket, NetworkMessage.MSG_TYPES['DISCONNECT'],
                               {'message': 'Server shutting down'})
                    user.socket.close()
                except:
                    pass
            self.users.clear()
        
        # Close server socket
        if self.server_socket:
            try:
                self.server_socket.close()
            except:
                pass
        
        print("[SERVER] Stopped")
