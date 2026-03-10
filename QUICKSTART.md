# Quick Start Guide - MES Messenger

Get started with MES Messenger in just a few steps!

## 5-Minute Setup

### Step 1: Install Requirements (1 minute)
```bash
pip install pygame
```

### Step 2: Start the Server (1 minute)
```bash
cd e:\MES\mes_duchoang
python main.py
```

A pygame window will appear. 
1. Enter a password: `123456`
2. Keep port as `5555`
3. Click "Start Server"
4. Server will show "✓ Server started successfully!"

### Step 3: Connect a Client (1 minute)

Open a new terminal window:
```bash
python mes_client.py --username Alice --password 123456
```

### Step 4: Send Messages (2 minutes)

In the client terminal, type and send messages:
```
> Hello World!
> How is everyone?
> /quit
```

Messages will appear on the server!

## Multi-Client Example

### Terminal 1: Start Server
```bash
python main.py
# Setup with password: "secure123"
# Click Start Server
```

### Terminal 2: Client Alice
```bash
python mes_client.py --username Alice --password secure123
```

### Terminal 3: Client Bob
```bash
python mes_client.py --username Bob --password secure123
```

Now Alice and Bob can chat with each other!

## Network Example

### Computer A (Server)
```bash
python main.py
# Note the IP address (e.g., 192.168.1.100)
# Start with password "mypass"
```

### Computer B (Client - Different Machine)
```bash
python mes_client.py --host 192.168.1.100 --username User1 --password mypass
```

## Features to Try

### Send Server Announcement
In the running server GUI, type a message in the input box and click Send. It broadcasts to all users.

### View Connected Users
In the server GUI, the right panel shows all connected users in real-time.

### View Message History
The main display area shows all messages with timestamps.

## Commands in Client

While connected, you can use:
- Type normally to send messages
- `/users` - See connected users
- `/quit` - Disconnect from server
- `/help` - Show available commands

## Keyboard Shortcuts

- **Enter** - Send message
- **Backspace** - Delete characters
- **Mouse scroll** - Scroll through messages

## Common Settings

**Change Server Port (if 5555 is in use):**
1. In server GUI, set port to 6000 (or any available port)
2. In clients: `--port 6000`

**Use Different Password:**
1. In server GUI, change password to your choice
2. Clients use the same password: `--password yourpassword`

## What's Next?

After testing:
1. Read [README.md](README.md) for detailed features
2. See [INSTALL.md](INSTALL.md) for advanced setup
3. Modify code in `/mes/gui/` to customize the appearance
4. Add new features to `/mes/server/server.py` and `/mes/client/client.py`

## Support

- Check firewall settings if connections fail
- Verify server is running before connecting clients
- Use `localhost` for testing on the same computer
- Use your machine's IP address for network testing

---

Enjoy using MES Messenger! 🚀
