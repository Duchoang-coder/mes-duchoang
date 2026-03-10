# Installation Guide

## Prerequisites

- Python 3.7 or higher
- pip (Python package manager)
- Internet connection for downloading dependencies

## Installation Steps

### 1. Clone/Download the Project

```bash
cd e:\MES\mes_duchoang
```

### 2. Install Dependencies

**Option A: Using requirements.txt**
```bash
pip install -r requirements.txt
```

**Option B: Direct package installation**
```bash
pip install pygame
```

### 3. Install MES Messenger

**Option A: Development Installation (Recommended for Testing)**
```bash
pip install -e .
```

**Option B: Regular Installation**
```bash
python setup.py install
```

### 4. Verify Installation

Check if pygame is installed:
```bash
python -c "import pygame; print(pygame.__version__)"
```

## Testing the Installation

### Test 1: Start the Server

```bash
python main.py
```

Expected output:
- A pygame window should appear
- You should see the server setup screen
- Enter a password (e.g., "test123")
- Click "Start Server"
- You should see "Server started successfully!"

### Test 2: Connect a Client (in another terminal/computer)

**Local test (same computer, different terminal):**
```bash
python mes_client.py --username TestUser --password test123
```

**Remote test (different computer):**
```bash
python mes_client.py --host <server_ip> --port 5555 --username TestUser --password test123
```

Replace `<server_ip>` with the IP address of the server machine.

### Test 3: Send a Message

In the client terminal:
```
> Hello from client!
> /quit
```

You should see the message appear in the server GUI.

## Troubleshooting Installation

### Issue: "pygame module not found"
**Solution:**
```bash
pip install pygame --upgrade
```

### Issue: "Permission denied" on Linux/Mac
**Solution:**
```bash
pip install --user pygame
```

### Issue: Port 5555 already in use
**Solution:**
Change the port in the server setup (e.g., use 6000)

### Issue: Cannot connect to server
**Solution:**
- Verify the server is running
- Check firewall settings
- Verify correct IP address and port
- Try with "localhost" if on same machine

## Using Command-Line Scripts (After Installation)

Once installed with `pip install -e .`, you can use:

```bash
# Start server
mes-server

# Start client
mes-client --username YourName
```

## Creating Executable Scripts (Windows)

To create desktop shortcuts for easy execution:

**Create `start_server.bat`:**
```batch
@echo off
python main.py
```

**Create `start_client.bat`:**
```batch
@echo off
python mes_client.py --username %USERNAME%
```

## Uninstalling

```bash
pip uninstall mes-duchoang
```

---

For more information, see [README.md](README.md)
