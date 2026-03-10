"""CLI Client for MES Messenger"""
import sys
import os
import argparse
from typing import Optional

# Add package to path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from mes.client.client import MessengerClient


class ClientCLI:
    """Command-line interface for messenger client"""
    
    def __init__(self, host: str, port: int):
        self.client = MessengerClient(host, port)
        self.running = False
    
    def on_message_received(self, message_data: dict):
        """Handle incoming message callback"""
        sender = message_data.get('sender', 'Unknown')
        text = message_data.get('message', '')
        timestamp = message_data.get('timestamp', '')
        
        print(f"\n[{timestamp}] {sender}: {text}")
        print("> ", end="", flush=True)
    
    def on_user_list_updated(self, users: list):
        """Handle user list update callback"""
        print(f"\n[USERS ONLINE] {', '.join(users)}")
    
    def on_status_changed(self, connected: bool, message: str):
        """Handle connection status callback"""
        if connected:
            print(f"✓ {message}")
        else:
            print(f"✗ {message}")
    
    def start(self, username: str, password: str):
        """Start the client"""
        print("Connecting to server...")
        
        success, message = self.client.connect(username, password)
        
        if not success:
            print(f"Connection failed: {message}")
            return False
        
        print(f"Connected! {message}")
        
        # Register callbacks
        self.client.register_message_callback(self.on_message_received)
        self.client.register_user_list_callback(self.on_user_list_updated)
        self.client.register_status_callback(self.on_status_changed)
        
        self.running = True
        return True
    
    def run_input_loop(self):
        """Run the input loop for sending messages"""
        print("\nCommands:")
        print("  /quit - Exit the messenger")
        print("  /users - List connected users")
        print("  /help - Show this help message")
        print("\nType your message and press Enter to send:\n")
        
        try:
            while self.running and self.client.connected:
                try:
                    message = input("> ")
                    
                    if not message:
                        continue
                    
                    if message.lower() == "/quit":
                        print("Disconnecting...")
                        break
                    elif message.lower() == "/users":
                        # Request user list (would need to implement in client)
                        print("(User list is updated automatically)")
                    elif message.lower() == "/help":
                        print("Commands: /quit, /users, /help")
                    else:
                        if not self.client.send_message(message):
                            print("Failed to send message")
                
                except KeyboardInterrupt:
                    print("\nDisconnecting...")
                    break
        
        finally:
            self.client.disconnect()
            self.running = False
            print("Disconnected from server")


def main():
    """Main entry point for CLI client"""
    parser = argparse.ArgumentParser(
        description="MES Messenger Client",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  mes_client --host localhost --username Admin
  mes_client -h 192.168.1.100 -p 6000 -u john
        """
    )
    
    parser.add_argument(
        "--host", "-h",
        default="localhost",
        help="Server host (default: localhost)"
    )
    
    parser.add_argument(
        "--port", "-p",
        type=int,
        default=5555,
        help="Server port (default: 5555)"
    )
    
    parser.add_argument(
        "--username", "-u",
        required=True,
        help="Your username"
    )
    
    parser.add_argument(
        "--password", "-pw",
        help="Server password (if not provided, will be prompted)"
    )
    
    args = parser.parse_args()
    
    password = args.password
    if not password:
        import getpass
        password = getpass.getpass("Enter server password: ")
    
    # Create and start client
    cli = ClientCLI(args.host, args.port)
    
    if cli.start(args.username, password):
        cli.run_input_loop()
    else:
        sys.exit(1)


if __name__ == "__main__":
    main()
