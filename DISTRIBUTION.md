# Distribution Guide - Making MES Messenger Available via pip

## 🚀 Local Installation (Testing)

### Step 1: Build the Package

Navigate to the project directory and build:

```bash
cd e:\MES\mes_duchoang

# Install build tools
pip install build twine

# Build the package
python -m build
```

This creates:
- `dist/mes_duchoang-1.0.0.tar.gz` (source distribution)
- `dist/mes_duchoang-1.0.0-py3-none-any.whl` (wheel)

### Step 2: Install Locally (for Testing)

**Option A: Install in development mode (recommended for testing)**
```bash
pip install -e .
```

**Option B: Install from built wheel**
```bash
pip install dist/mes_duchoang-1.0.0-py3-none-any.whl
```

### Step 3: Test Installation

After installation, test the commands:

```bash
# Start server
mes-server

# In another terminal, start client
mes-client --username TestUser --password test123
```

Or still use direct script calls:
```bash
python main.py
python mes_client.py --username TestUser
```

---

## 📦 Publishing to PyPI (For Public Distribution)

### Step 1: Create PyPI Account

1. Go to https://pypi.org/account/register/
2. Create a free account
3. Verify your email

### Step 2: Create PyPI Token

1. Login to PyPI
2. Go to Account Settings → API Tokens
3. Create a token with repository scope for `mes-duchoang`
4. Save the token (you'll use it once)

### Step 3: Configure Local Environment

Create `~/.pypirc` file:

**On Windows:**
```
C:\Users\YourUsername\.pypirc
```

**Content:**
```ini
[distutils]
index-servers =
    pypi

[pypi]
repository = https://upload.pypi.org/legacy/
username = __token__
password = pypi_xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx
```

(Replace the `xxx` with your actual token from PyPI)

### Step 4: Build and Upload

```bash
cd e:\MES\mes_duchoang

# Clean old builds
rmdir /s /q build dist *.egg-info

# Build fresh distributions
python -m build

# Upload to PyPI
twine upload dist/*
```

### Step 5: Verify on PyPI

Visit: https://pypi.org/project/mes-duchoang/

---

## ✅ After Publishing - Other Users Can Install With

### Simple Installation
```bash
pip install mes-duchoang
```

### Run Server
```bash
mes-server
```

### Run Client
```bash
mes-client --username YourName --password serverpassword
```

---

## 📝 Complete Installation Instructions for Others

### On Server Computer

```bash
# Install from PyPI
pip install mes-duchoang

# Run server
mes-server

# In the GUI:
# 1. Enter password: (e.g., secure123)
# 2. Click "Start Server"
# 3. Note your IP address
```

### On Client Computer(s)

```bash
# Install from PyPI
pip install mes-duchoang

# Connect to server (replace IP with your server's IP)
mes-client --host 192.168.1.100 --username Alice --password secure123
```

---

## 🐛 Troubleshooting Installation

### Issue: "Command 'mes-server' not found"

**Solution:** Ensure pip installed the package correctly
```bash
pip list | grep mes-duchoang
```

If not listed, reinstall:
```bash
pip install --force-reinstall mes-duchoang
```

### Issue: "pygame not found"

**Solution:** Install pygame dependency manually
```bash
pip install pygame
```

### Issue: "Permission denied" on Linux/Mac

**Solution:** Use user installation
```bash
pip install --user mes-duchoang
```

### Issue: Upload fails to PyPI

**Solution:** Check credentials
```bash
# Use token authentication directly
twine upload --username __token__ --password pypi_xxxxx dist/*
```

---

## 📋 Package Versioning

If you update the package:

1. Update version in `setup.py`:
   ```python
   version="1.1.0",  # Increment version
   ```

2. Rebuild and upload:
   ```bash
   python -m build
   twine upload dist/*
   ```

3. New version available on PyPI!

---

## 🔄 Full Distribution Workflow

```bash
# 1. Make code changes
# 2. Test locally
pip install -e .
mes-server

# 3. Update version in setup.py
# version="1.1.0"

# 4. Clean old builds
rmdir /s /q build dist *.egg-info

# 5. Build new distributions
python -m build

# 6. Upload to PyPI
twine upload dist/*

# 7. Verify on PyPI
# Visit https://pypi.org/project/mes-duchoang/

# 8. Others can now install
pip install --upgrade mes-duchoang
```

---

## 📊 Current Package Status

- **Name:** mes-duchoang
- **Current Version:** 1.0.0
- **Python:** 3.7+
- **Main Dependency:** pygame>=2.0.0
- **Entry Points:**
  - `mes-server` → Starts GUI server
  - `mes-client` → Starts CLI client

---

## 🎯 Quick Reference

| Task | Command |
|------|---------|
| Local install (dev) | `pip install -e .` |
| Build package | `python -m build` |
| Upload to PyPI | `twine upload dist/*` |
| Install from PyPI | `pip install mes-duchoang` |
| Run server | `mes-server` |
| Run client | `mes-client --username User` |
| Update package | Bump version, rebuild, upload |

---

## 🌍 After Publication

Once on PyPI, anyone can install with a single command:

```bash
pip install mes-duchoang
```

No need to download files manually or clone repositories! 🎉

---

**Your MES Messenger is ready to share with the world!**

For help, refer to:
- PyPI Documentation: https://pypi.org/
- setuptools Guide: https://setuptools.pypa.io/
- twine Documentation: https://twine.readthedocs.io/
