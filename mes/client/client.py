"""MES Messenger Client Module"""
import socket
import threading
import sys
import os
from typing import Optional, Callable, List, Dict, Tuple

# Add parent directory to path for imports
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from utils.network import send_message, receive_message, NetworkMessage


class MessengerClient:
    """Messenger Client for connecting to server"""
    
    def __init__(self, host: str = 'localhost', port: int = 5555):
        self.host = host
        self.port = port
        self.socket = None
        self.connected = False
        self.username = None
        self.message_callbacks: List[Callable] = []
        self.user_list_callbacks: List[Callable] = []
        self.status_callbacks: List[Callable] = []
    
    def connect(self, username: str, password: str) -> Tuple[bool, str]:
        """Connect to server with username and password"""
        try:
            self.socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            self.socket.connect((self.host, self.port))
            
            # Send authentication
            auth_sent = send_message(self.socket, NetworkMessage.MSG_TYPES['AUTH'],
                                    {'username': username, 'password': password})
            
            if not auth_sent:
                return False, "Failed to send authentication"
            
            # Receive authentication response
            result = receive_message(self.socket)
            if result is None:
                return False, "No response from server"
            
            msg_type, data = result
            
            if msg_type != NetworkMessage.MSG_TYPES['AUTH_RESPONSE']:
                return False, "Unexpected response from server"
            
            success = data.get('success', False)
            message = data.get('message', 'Unknown error')
            
            if success:
                self.connected = True
                self.username = username
                self._call_status_callbacks(True, f"Connected as {username}")
                
                # Start receiving messages
                recv_thread = threading.Thread(target=self._receive_loop, daemon=True)
                recv_thread.start()
                
                return True, message
            else:
                self.socket.close()
                return False, message
                
        except Exception as e:
            return False, f"Connection error: {str(e)}"
    
    def disconnect(self):
        """Disconnect from server"""
        if self.connected:
            try:
                send_message(self.socket, NetworkMessage.MSG_TYPES['DISCONNECT'], {})
                self.socket.close()
            except:
                pass
            finally:
                self.connected = False
                self.username = None
                self._call_status_callbacks(False, "Disconnected from server")
    
    def send_message(self, message: str) -> bool:
        """Send a message to server"""
        if not self.connected:
            return False
        
        return send_message(self.socket, NetworkMessage.MSG_TYPES['MESSAGE'],
                          {'message': message})
    
    def _receive_loop(self):
        """Receive messages from server"""
        while self.connected:
            try:
                result = receive_message(self.socket)
                
                if result is None:
                    self.disconnect()
                    break
                
                msg_type, data = result
                
                if msg_type == NetworkMessage.MSG_TYPES['MESSAGE']:
                    self._call_message_callbacks(data)
                
                elif msg_type == NetworkMessage.MSG_TYPES['USER_LIST']:
                    users = data.get('users', [])
                    self._call_user_list_callbacks(users)
                
                elif msg_type == NetworkMessage.MSG_TYPES['DISCONNECT']:
                    self.disconnect()
                    break
                
                elif msg_type == NetworkMessage.MSG_TYPES['ERROR']:
                    error_msg = data.get('message', 'Unknown error')
                    self._call_status_callbacks(False, f"Error: {error_msg}")
                    
            except Exception as e:
                if self.connected:
                    print(f"Receive error: {e}")
                self.disconnect()
                break
    
    def register_message_callback(self, callback: Callable):
        """Register callback for new messages"""
        self.message_callbacks.append(callback)
    
    def register_user_list_callback(self, callback: Callable):
        """Register callback for user list updates"""
        self.user_list_callbacks.append(callback)
    
    def register_status_callback(self, callback: Callable):
        """Register callback for connection status"""
        self.status_callbacks.append(callback)
    
    def _call_message_callbacks(self, message_data: Dict):
        """Call all registered message callbacks"""
        for callback in self.message_callbacks:
            try:
                callback(message_data)
            except Exception as e:
                print(f"Callback error: {e}")
    
    def _call_user_list_callbacks(self, users: List[str]):
        """Call all registered user list callbacks"""
        for callback in self.user_list_callbacks:
            try:
                callback(users)
            except Exception as e:
                print(f"Callback error: {e}")
    
    def _call_status_callbacks(self, connected: bool, message: str):
        """Call all registered status callbacks"""
        for callback in self.status_callbacks:
            try:
                callback(connected, message)
            except Exception as e:
                print(f"Callback error: {e}")
