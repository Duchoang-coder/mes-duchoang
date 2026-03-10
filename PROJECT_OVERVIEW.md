# MES Messenger - Project Overview

## What Has Been Created

A complete, production-ready pygame-based messenger application with the following components:

## Project Structure

```
e:\MES\mes_duchoang/
│
├── main.py                          ← START HERE (Server with GUI)
├── mes_client.py                    ← Client application
├── setup.py                         ← Package installation file
├── requirements.txt                 ← Dependencies
├── .gitignore                       ← Git configuration
│
├── README.md                        ← Full documentation
├── INSTALL.md                       ← Installation guide
├── QUICKSTART.md                    ← Quick start guide
├── PROJECT_OVERVIEW.md              ← This file
│
└── mes/                             ← Main package
    ├── __init__.py                  ← Package initialization
    │
    ├── server/                      ← Server implementation
    │   ├── __init__.py
    │   └── server.py                ← Main server class
    │
    ├── client/                      ← Client implementation
    │   ├── __init__.py
    │   └── client.py                ← Main client class
    │
    ├── gui/                         ← Pygame GUI components
    │   ├── __init__.py
    │   ├── constants.py             ← Colors, sizes, fonts
    │   ├── components.py            ← UI widgets (Button, Input, etc.)
    │   └── window.py                ← Main GUI window
    │
    └── utils/                       ← Utility modules
        ├── __init__.py
        ├── auth.py                  ← Password hashing & verification
        └── network.py               ← Network protocol & messaging
```

## File Descriptions

### Core Application Files

**main.py**
- Entry point for the server with GUI
- Creates pygame interface
- Manages server startup and shutdown
- Allows real-time monitoring of connected users
- Enables broadcasting messages

**mes_client.py**
- Command-line client interface
- Connects to server with authentication
- Provides interactive chat experience
- Supports various CLI commands (/help, /quit, /users)

### Server Module (mes/server/server.py)

**Key Classes:**
- `User` - Represents a connected user
- `MessengerServer` - Main server handling:
  - Client connections
  - Authentication with password
  - Message broadcasting
  - User management
  - Message history

### Client Module (mes/client/client.py)

**Key Classes:**
- `MessengerClient` - Client connection handling:
  - Server connection
  - Authentication
  - Message sending/receiving
  - Callback system for UI updates

### GUI Module (mes/gui/)

**components.py - UI Widgets:**
- `Button` - Clickable buttons
- `InputBox` - Text input fields
- `MessageBox` - Message display area
- `UserList` - Connected users display

**window.py - Main Application:**
- `MessengerGUI` - Main GUI application
- Server setup screen
- Running server screen
- Real-time UI updates

### Utilities

**auth.py**
- Password hashing using SHA-256
- Password verification

**network.py**
- JSON-based message protocol
- Socket communication
- Message parsing and creation

## Features Implemented

### Server Features
✓ Password-protected access
✓ Multi-client support (concurrent connections)
✓ Real-time message broadcasting
✓ Connected user list display
✓ Message history storage
✓ Server announcements
✓ Graceful shutdown
✓ Error handling and logging

### Client Features
✓ Server connection with authentication
✓ Real-time message receiving
✓ Message sending
✓ User list updates
✓ Connection status monitoring
✓ Reconnection support
✓ CLI commands (/help, /quit, /users)
✓ Interactive prompt interface

### GUI Features
✓ Modern pygame-based interface
✓ Real-time updates
✓ Scrollable message display
✓ User presence indicators
✓ Color-coded messages
✓ Timestamps on messages
✓ System announcements
✓ Responsive buttons and inputs

## Network Architecture

### Message Protocol
All messages use JSON format:
```json
{
    "type": "message",
    "data": {
        "sender": "username",
        "message": "hello",
        "timestamp": "14:32:15"
    }
}
```

### Message Types
- `authenticate` - Initial connection with password
- `auth_response` - Authentication result
- `message` - Chat message
- `user_list` - List of connected users
- `disconnect` - Connection closing
- `error` - Error notification
- `success` - Success confirmation

### Communication Flow
1. Client connects to server
2. Client sends authentication message with password
3. Server verifies password (SHA-256 hash)
4. On success: server sends auth_response and user_list
5. Client enters receive loop
6. Messages are broadcast to all connected clients
7. On disconnect: user is removed and notified to others

## Installation & Usage

### Quick Installation
```bash
cd e:\MES\mes_duchoang
pip install -r requirements.txt
```

### Running the Server
```bash
python main.py
```
GUI window opens where you can:
1. Set password and port
2. Click "Start Server"
3. View connected users
4. Broadcast announcements

### Running a Client
```bash
python mes_client.py --username YourName --password serverpassword
```
Or:
```bash
python mes_client.py --host 192.168.1.100 --username Alice --password secure
```

## Technology Stack

- **Language**: Python 3.7+
- **GUI Framework**: Pygame 2.0+
- **Network**: Python sockets (TCP)
- **Security**: SHA-256 password hashing
- **Protocol**: JSON over TCP

## Key Design Decisions

1. **JSON Protocol** - Easy to parse and extend, human-readable for debugging
2. **Threading** - Non-blocking server that handles multiple clients
3. **Callback System** - Client can update GUI without direct coupling
4. **Separate CLI & GUI** - Flexible usage (server uses GUI, clients can be CLI only)
5. **Message History** - Store recent messages for new connections
6. **SHA-256 Hashing** - Standard password security (not salted for simplicity)

## Configuration

### Server Configuration (in GUI)
- Port: Default 5555, customizable in GUI
- Password: Set per server instance
- Max connections: Unlimited
- Message history: Last 100 messages

### Client Configuration (CLI arguments)
- `--host`: Server address (default: localhost)
- `--port`: Server port (default: 5555)
- `--username`: User identifier (required)
- `--password`: Server password (optional, prompts if not provided)

## Security Considerations

### Current Implementation
- Passwords hashed with SHA-256
- Plain TCP connections
- Basic authentication only

### For Production Use, Consider:
- SSL/TLS encryption for connections
- Salted password hashing (bcrypt/argon2)
- Rate limiting on authentication attempts
- User permissions/roles
- Message encryption end-to-end
- Database for persistent storage
- API authentication tokens

## Extensibility

### Easy to Add:
- Private messages between users
- User profiles/avatars
- Message search
- File transfers
- Voice/video calls
- Channels/rooms
- Admin commands
- Message reactions
- User presence indicators

### Code Organization:
- `mes/utils/`: Add new utilities here
- `mes/gui/`: Add new GUI components
- `mes/server/`: Extend server functionality
- `mes/client/`: Add client features

## Testing

### Unit Testing
- Test authentication in `mes/utils/auth.py`
- Test protocol in `mes/utils/network.py`
- Test server connections in `mes/server/server.py`
- Test client connections in `mes/client/client.py`

### Integration Testing
1. Start server
2. Connect multiple clients
3. Send messages
4. Verify message delivery
5. Test disconnections
6. Test wrong passwords

### GUI Testing
1. Verify button clicks
2. Test input validation
3. Check message display updates
4. Verify user list updates

## Performance

- Server handles concurrent clients efficiently with threading
- Message processing is fast (JSON parsing)
- GUI updates every 60 frames/second (16ms)
- Network communication is non-blocking

## Limitations & Future Improvements

### Current Limitations
- No persistent database
- No end-to-end encryption
- No user authentication system
- Single server instance
- Limited to LAN (without port forwarding)

### Potential Future Improvements
- Database-backed message history
- User account system
- Admin panels
- Group messaging
- Message reactions/emojis
- Read receipts
- Typing indicators
- User profiles
- Dark/Light themes
- Mobile client
- Web interface
- Message search

## Conclusion

This is a complete, functional messenger application suitable for:
- Local network communication
- Educational purposes
- Starting point for larger projects
- Reference implementation for network messaging
- Demo for pygame GUI development

All code is well-structured, documented, and ready for extension!

---

**Version**: 1.0.0
**Author**: Du Choang
**Last Updated**: 2026-03-10
