"""Network utilities for MES Messenger"""
import json
import socket
from typing import Optional, Tuple, Dict, Any


class NetworkMessage:
    """Message protocol for network communication"""
    
    MSG_TYPES = {
        'AUTH': 'authenticate',
        'AUTH_RESPONSE': 'auth_response',
        'MESSAGE': 'message',
        'USER_LIST': 'user_list',
        'DISCONNECT': 'disconnect',
        'ERROR': 'error',
        'SUCCESS': 'success',
    }
    
    @staticmethod
    def create_message(msg_type: str, data: Dict[str, Any]) -> str:
        """Create a JSON message"""
        message = {
            'type': msg_type,
            'data': data
        }
        return json.dumps(message)
    
    @staticmethod
    def parse_message(msg_str: str) -> Optional[Tuple[str, Dict[str, Any]]]:
        """Parse a JSON message"""
        try:
            message = json.loads(msg_str)
            return message.get('type'), message.get('data', {})
        except json.JSONDecodeError:
            return None


def send_message(sock: socket.socket, msg_type: str, data: Dict[str, Any]) -> bool:
    """Send a message over socket"""
    try:
        message = NetworkMessage.create_message(msg_type, data)
        message_bytes = (message + '\n').encode('utf-8')
        sock.sendall(message_bytes)
        return True
    except Exception as e:
        print(f"Send error: {e}")
        return False


def receive_message(sock: socket.socket, buffer_size: int = 4096) -> Optional[Tuple[str, Dict[str, Any]]]:
    """Receive a message from socket"""
    try:
        data = sock.recv(buffer_size)
        if not data:
            return None
        
        message_str = data.decode('utf-8').strip()
        if not message_str:
            return None
            
        return NetworkMessage.parse_message(message_str)
    except Exception as e:
        print(f"Receive error: {e}")
        return None
