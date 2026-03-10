# For Users: How to Install and Use MES Messenger

## 🚀 3-Step Installation

### Step 1: Install from pip

```bash
pip install mes-duchoang
```

That's it! The software and all dependencies are now installed.

### Step 2: Run the Server (on one computer)

```bash
mes-server
```

A pygame window will appear:
1. Enter a password (create one, e.g., `mypassword123`)
2. Click "Start Server"
3. Note the IP address shown above the window or find it with `ipconfig`

### Step 3: Run Clients (on other computers)

```bash
mes-client --username YourName --password mypassword123
```

Or with custom server IP:
```bash
mes-client --host 192.168.1.100 --username YourName --password mypassword123
```

---

## 💻 Examples

### Example 1: Everyone on Same WiFi Network

**Computer A (Server):**
```bash
mes-server
# Sets password: "office123"
# Your IP is: 192.168.1.50
```

**Computer B (Client):**
```bash
mes-client --host 192.168.1.50 --username Alice --password office123
```

**Computer C (Client):**
```bash
mes-client --host 192.168.1.50 --username Bob --password office123
```

Now Alice and Bob can chat!

### Example 2: Testing on Same Computer

**Terminal 1 (Server):**
```bash
mes-server
# Password: test
```

**Terminal 2 (Client 1):**
```bash
mes-client --username User1 --password test
```

**Terminal 3 (Client 2):**
```bash
mes-client --username User2 --password test
```

---

## 📱 Finding Your Server IP Address

### Windows
```bash
ipconfig
```
Look for **IPv4 Address** (e.g., 192.168.1.100)

### Mac
```bash
ifconfig
```

### Linux
```bash
hostname -I
```

---

## 🎮 Using the Server GUI

Once `mes-server` is running, you see:

**Left Panel:**
- Shows all messages from users
- Auto-scrolls to latest message
- Displays timestamps

**Right Panel:**
- Lists all connected users
- Shows total user count
- Updates in real-time

**Bottom:**
- Type announcement message
- Click "Send" to broadcast to all users
- Click "Stop Server" to shutdown

---

## 💬 Using the Client

Once `mes-client` is running, you see a terminal prompt:

```
✓ Connection successful!
✓ Connected as Alice!

> Type your message here
```

### Available Commands

| Command | What it does |
|---------|-------------|
| Type message + Enter | Send message to everyone |
| `/users` | See all connected users |
| `/quit` | Disconnect and exit |
| `/help` | Show available commands |

### Example Session

```
mes-client --username John --password office123

✓ Connection successful!
✓ Connected as John!
[14:30:15] Alice: Hello everyone!
[14:30:18] Bob: Hi Alice!

> Hello! I just joined
[14:30:22] John: Hello! I just joined

> How is everyone?
[14:30:25] John: How is everyone?

> /users
[USERS ONLINE] Alice, Bob, John

> /quit
Disconnecting...
```

---

## 🔐 Password Tips

- **Create a strong password** for security
- **Remember your password** - you'll need it for all clients
- **Passwords are case-sensitive:** "Test123" ≠ "test123"
- **Share safely** with only people you trust

---

## 🆘 Troubleshooting

### "Connection refused"
- ✓ Make sure server is running (`mes-server`)
- ✓ Use correct IP address
- ✓ Check firewall isn't blocking port 5555

### "Invalid password"
- ✓ Password is case-sensitive
- ✓ Make sure you're using exact password from server
- ✓ Double-check for typos

### "pygame not found"
```bash
pip install pygame
```

### "Command not found"
```bash
# Reinstall the package
pip install --force-reinstall mes-duchoang
```

### "Port 5555 already in use"
- Stop the server (`ctrl+c`)
- Try again

---

## 🌐 Network Setup

### Same WiFi (Easiest)
1. All computers on same WiFi
2. Server tells its IP
3. Clients connect to that IP
4. Done! 🎉

### Different Networks (Advanced)
Need your **public IP** and **port forwarding** on router:
1. Find public IP: Visit whatismyipaddress.com
2. Router port forwarding: 5555 → computer:5555
3. Clients use public IP instead

---

## 📊 Performance Notes

- ✅ Works with 10+ clients simultaneously
- ✅ Messages deliver in <100ms on LAN
- ✅ Low CPU/memory usage
- ✅ Automatic reconnection support

---

## 🎯 Quick Checklist

**Before starting:**
- [ ] `pip install mes-duchoang` completed
- [ ] All computers on same network
- [ ] Firewall allows port 5555

**Server setup:**
- [ ] `mes-server` running
- [ ] Password set
- [ ] IP address noted

**Client setup:**
- [ ] `mes-client` command typed correctly
- [ ] Correct server IP
- [ ] Correct password
- [ ] Connected successfully

---

## 🏃 TL;DR (Quick Start)

```bash
# Server
pip install mes-duchoang
mes-server
# Set password, click Start

# Client (in another terminal/computer)
pip install mes-duchoang
mes-client --host 192.168.1.100 --username YourName --password yourpassword

# Done! Start chatting!
```

---

## 📞 Need Help?

1. Check troubleshooting section above
2. Verify server is running
3. Check network connectivity
4. Verify IP address is correct
5. Try with `localhost` if testing on same computer

---

**Happy Chatting! 💬**
