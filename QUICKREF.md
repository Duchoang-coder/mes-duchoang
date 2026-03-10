# Quick Reference Card

## 📍 Project Location
```
e:\MES\mes_duchoang\
```

## 📦 Installation

```bash
# Go to project directory
cd e:\MES\mes_duchoang

# Install dependencies
pip install pygame

# Or from requirements file
pip install -r requirements.txt
```

## 🚀 Start Server

```bash
# From e:\MES\mes_duchoang directory
python main.py
```

**In GUI:**
1. Enter password (e.g., `test123`)
2. Port stays `5555` (optional change)
3. Click "Start Server"

## 🔌 Connect Clients

```bash
# Basic usage
python mes_client.py --username YourName --password test123

# With custom host/port
python mes_client.py --host 192.168.1.100 --port 5555 --username Alice --password test123

# Shortened form
python mes_client.py -u Alice -pw test123

# Without password (will prompt)
python mes_client.py -u Bob
```

## 📝 Common Commands

### In Terminal (Client)
```
Type and Enter: Send message
/quit           Exit
/users          Show connected users
/help           Show commands
```

### Server GUI
```
Type message + Send   → Broadcast to all users
Stop Server          → Shut down server
Window X             → Close server
```

## 🔍 File Structure at a Glance

```
e:\MES\mes_duchoang
├── main.py                      ← Server entry point
├── mes_client.py                ← Client entry point
├── setup.py                     ← Installation file
├── requirements.txt             ← Dependencies
├── README.md                    ← Full docs
├── QUICKSTART.md                ← 5-min guide
├── SUMMARY.md                   ← This overview
└── mes/
    ├── server/
    │   └── server.py           ← Server logic
    ├── client/
    │   └── client.py           ← Client logic
    ├── gui/
    │   ├── window.py           ← GUI window
    │   └── components.py       ← GUI widgets
    └── utils/
        ├── auth.py             ← Password hash
        └── network.py          ← Protocol
```

## 💾 Installation (Alternative - Pip Package)

```bash
cd e:\MES\mes_duchoang
pip install -e .
```

Then use:
```bash
mes-server                      # Start server
mes-client --username YourName  # Start client
```

## 🌐 Network Examples

### Local Machine (Testing)
**Terminal 1:**
```bash
python main.py
```

**Terminal 2:**
```bash
python mes_client.py --username User1 --password test
```

### Different Computers
**Computer A (192.168.1.100):**
```bash
python main.py
# Set password, click Start
```

**Computer B:**
```bash
python mes_client.py --host 192.168.1.100 --username User2 --password <same>
```

## 🔐 Security Setup

### Simple Password (for testing)
```bash
python main.py
# Enter password: test
# Start server
```

### Strong Password (for real use)
```bash
python main.py
# Enter password: MySecure!Pass#123
# Start server
```

## ⚙️ Troubleshooting Commands

```bash
# Check python version (need 3.7+)
python --version

# Check pygame installed
python -c "import pygame; print(pygame.__version__)"

# Test server locally
python main.py
# Then in another terminal:
python mes_client.py --username TestUser --password password

# Find your IP address
ipconfig                    # Windows
ifconfig                    # Mac/Linux

# Test connection to server
ping 192.168.1.100         # Replace with server IP
```

## 📊 Feature List

| Feature | Server | Client |
|---------|--------|--------|
| GUI Interface | ✅ Pygame | ✅ CLI |
| Send Messages | ✅ Broadcast | ✅ Direct |
| Receive Messages | ✅ Display | ✅ Terminal |
| User List | ✅ GUI Panel | ✅ Command |
| Authentication | ✅ Password | ✅ Password |
| Connect/Disconnect | ✅ Manage | ✅ Easy |
| Announcements | ✅ Send | ✅ Receive |
| History | ✅ Stored | ✅ Display |

## 🎯 Typical Workflow

```
1. Start Server (main.py)           → GUI appears
2. Set password & click Start       → Server running
3. Open new terminal                → 
4. Run client (mes_client.py)       → Connected
5. Type messages                    → Appear for all
6. Multiple clients can join        → All see same messages
7. Stop server when done            → Graceful shutdown
```

## 🔌 Port Management

| Port | Default | Change in |
|------|---------|-----------|
| Server Listen | 5555 | Main.py GUI |
| Client Connect | 5555 | CLI argument |

If 5555 is busy:
```bash
# Server: use GUI to change to 6000
# Client: add --port 6000
python mes_client.py --host localhost --port 6000 --username User
```

## 💡 Pro Tips

✨ Use `localhost` for local testing
✨ Use IP address for network testing  
✨ Run `ipconfig` to find your IP
✨ Server password is case-sensitive
✨ Press Ctrl+C to force stop
✨ Check console for connection messages
✨ Firewall might block port 5555

## 📲 Quick Test Script

**save as `test.bat` (Windows):**
```batch
@echo off
start python main.py
timeout /t 3
start python mes_client.py --username TestUser1 --password test
start python mes_client.py --username TestUser2 --password test
```

Then run: `test.bat`

## 📞 Getting Help

1. Read SUMMARY.md ← Current file
2. Read QUICKSTART.md ← 5-minute guide
3. Read README.md ← Full docs
4. Check INSTALL.md ← Installation issues

## 🎨 Customization Quick Tips

- Change colors: `mes/gui/constants.py`
- Change fonts: `mes/gui/window.py` (line with FONT_)
- Add features: `mes/server/server.py`
- Modify GUI: `mes/gui/components.py`

---

**Everything you need to run MES Messenger!**

👉 **Start with:** `python main.py`

---

*Reference Card v1.0 | MES Messenger | 2026-03-10*
