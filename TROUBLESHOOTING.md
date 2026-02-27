# Common Issues & Solutions

## Installation Issues

### Issue: "Python is not installed" or "Python not found"

**Error Message:**
```
'python' is not recognized as an internal or external command
```

**Solutions:**
1. **Install Python**: Download from [python.org](https://www.python.org)
2. **Add to PATH**: During installation, check "Add Python to PATH"
3. **Use Full Path**: 
   ```powershell
   "C:\Users\YourName\AppData\Local\Programs\Python\Python311\python.exe" app.py
   ```
4. **Restart Terminal**: Close and reopen Command Prompt/PowerShell

---

### Issue: "ModuleNotFoundError: No module named 'flask'"

**Error Message:**
```
ModuleNotFoundError: No module named 'flask'
```

**Solutions:**
1. **Activate Virtual Environment**:
   - Windows: `venv\Scripts\activate`
   - macOS/Linux: `source venv/bin/activate`
   
2. **Reinstall Dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Check Python Path**:
   ```bash
   which python  # or 'where python' on Windows
   ```

---

### Issue: "pip: command not found"

**Solutions:**
```bash
# Use python -m pip instead
python -m pip install -r requirements.txt

# Update pip
python -m pip install --upgrade pip
```

---

### Issue: Virtual Environment Not Activating

**Windows PowerShell Error**: "cannot be loaded because running scripts is disabled"

**Solution**:
```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
venv\Scripts\activate
```

**macOS/Linux Permission Denied**:
```bash
chmod +x venv/bin/activate
source venv/bin/activate
```

---

## Runtime Issues

### Issue: "Address already in use" on port 5000

**Error Message:**
```
OSError: [Errno 48] Address already in use
```

**Solutions:**

1. **Use Different Port**:
   Edit `app.py`:
   ```python
   if __name__ == '__main__':
       app.run(debug=True, port=8000)  # Change 8000
   ```

2. **Kill Process Using Port**:
   
   **Windows**:
   ```powershell
   netstat -ano | findstr :5000
   taskkill /PID <PID> /F
   ```
   
   **macOS/Linux**:
   ```bash
   lsof -ti:5000 | xargs kill -9
   ```

3. **Wait a Moment**: Port might be slow to release

---

### Issue: "CUDA out of memory"

**Error Message:**
```
RuntimeError: CUDA out of memory. Tried to allocate X.XX GiB
```

**Solutions:**

1. **Force CPU Usage** - Edit `app.py`:
   ```python
   device = -1  # -1 = CPU, 0 = GPU
   ```

2. **Clear CUDA Cache**:
   ```python
   import torch
   torch.cuda.empty_cache()
   ```

3. **Use Smaller Model** - Edit `app.py`:
   ```python
   classifier = pipeline(
       "zero-shot-classification",
       model="distilbert-base-uncased",  # Smaller
       device=device
   )
   ```

4. **Increase Virtual Memory** (Windows):
   - Settings → System → Advanced → Environmental Variables
   - Set virtual memory (page file)

---

### Issue: Model Download is Stuck or Very Slow

**Solutions:**

1. **Check Internet Connection**: Ensure you have stable connection

2. **Pre-download Model**:
   ```bash
   python -c "from transformers import AutoTokenizer, AutoModelForSequenceClassification; AutoTokenizer.from_pretrained('facebook/bart-large-mnli'); AutoModelForSequenceClassification.from_pretrained('facebook/bart-large-mnli')"
   ```

3. **Set Cache Directory**:
   ```bash
   # Create a local cache
   mkdir huggingface_cache
   
   # Set environment variable
   # Windows (PowerShell):
   $env:HF_HOME = "$(Get-Location)\huggingface_cache"
   
   # macOS/Linux:
   export HF_HOME="$(pwd)/huggingface_cache"
   ```

4. **Use Different Model**:
   Edit `app.py` to use local model or smaller one

---

## Frontend Issues

### Issue: Chat Interface Not Loading

**Symptoms**: Blank page or "Cannot GET /"

**Solutions:**

1. **Check Flask is Running**: Terminal should show:
   ```
   Running on http://127.0.0.1:5000
   ```

2. **Clear Browser Cache**:
   - Press Ctrl+Shift+Delete
   - Clear all cache
   - Refresh page

3. **Check Browser Console** (F12):
   - Look for JavaScript errors
   - Check Network tab for failed requests

4. **Try Different Browser**: Test in Chrome, Firefox, or Edge

---

### Issue: "Cannot POST /api/chat" (404 Error)

**Solutions:**

1. **Verify Flask Routes**:
   - Check `app.py` has `@app.route('/api/chat')`
   - Flask must be running

2. **Check URL Format**:
   - Should be `http://localhost:5000` (not 127.0.0.1 in some cases)

3. **Check `static/script.js`**:
   - Verify fetch URL: `/api/chat`

---

### Issue: Chat Messages Not Appearing

**Solutions:**

1. **Check Browser Console** (F12 → Console):
   - Look for JavaScript errors
   - Check Network tab for API responses

2. **Verify Session Storage**:
   - F12 → Application → Session Storage
   - Should show chat history

3. **Check Browser Permissions**:
   - Allow Python app to access features

---

### Issue: Styling Looks Wrong (Colors, Layout Off)

**Solutions:**

1. **Hard Refresh Browser**:
   - Windows/Linux: Ctrl+Shift+R
   - macOS: Cmd+Shift+R

2. **Clear Browser Cache**:
   - Settings → Clear browsing data
   - Select "Cached images and files"

3. **Check CSS File Loaded**:
   - F12 → Network → Filter for CSS
   - Should show `style.css` loaded successfully

4. **Browser Zoom**:
   - Reset zoom: Ctrl+0
   - Responsive design works best at 100% zoom

---

## Model & AI Issues

### Issue: Model Takes Very Long to Load on First Run

**Expected Behavior**: First run may take 2-5 minutes because the model is being downloaded and cached.

**Solutions:**

1. **Be Patient**: Download is one-time only
2. **Monitor Download**: Terminal shows progress
3. **Check Disk Space**: Need ~3GB free
4. **Faster Internet**: Download faster with better connection

---

### Issue: Symptoms Not Being Recognized

**Example**: Input "I have pain in my arm" gets no medical conditions

**Solutions:**

1. **Use Common Symptoms**: Include recognized terms like:
   - headache, fever, cough, sore throat, nausea, fatigue, etc.

2. **Add Context**:
   - Instead of: "Pain"
   - Try: "I have leg pain and it's getting worse"

3. **Check Model Output**:
   - Add debug print in `app.py`:
   ```python
   print(f"User input: {user_input}")
   print(f"Conditions detected: {conditions}")
   ```

---

### Issue: Always Getting Same Conditions Regardless of Symptoms

**Solutions:**

1. **Restart Flask**: Stop (Ctrl+C) and run `python app.py` again

2. **Clear Session**:
   - Click "Clear" button in chat
   - Or delete .env and recreate it

3. **Check Model Loading**:
   - Look for errors in terminal during startup
   - Model should load successfully

4. **Model Debugging**:
   ```python
   from transformers import pipeline
   classifier = pipeline("zero-shot-classification")
   result = classifier("I have a fever", ["flu", "cold"])
   print(result)
   ```

---

## .env and Configuration Issues

### Issue: "SECRET_KEY not set" or Warnings about Configuration

**Solutions:**

1. **Create .env File**:
   ```bash
   cp .env.example .env
   ```

2. **Edit .env**:
   ```
   FLASK_ENV=development
   FLASK_DEBUG=True
   SECRET_KEY=your-secret-key-here
   ```

3. **Restart Flask** for changes to take effect

---

### Issue: Environment Variables Not Loading

**Solutions:**

1. **Ensure python-dotenv is Installed**:
   ```bash
   pip install python-dotenv
   ```

2. **File Name is Correct**: Must be `.env` (with dot)

3. **Use Full Path**:
   ```python
   from dotenv import load_dotenv
   from pathlib import Path
   
   env_path = Path(__file__).parent / '.env'
   load_dotenv(dotenv_path=env_path)
   ```

4. **Restart Python App** after .env changes

---

## Database/Session Issues

### Issue: Chat History Not Saving Between Sessions

**Solutions:**

1. **Check Session Configuration** in `app.py`:
   ```python
   app.config['SESSION_TYPE'] = 'filesystem'
   ```

2. **Clear Session Files**:
   - Delete `flask_session/` folder
   - Session will recreate on next run

3. **Browser Cookies Allowed**:
   - Check browser settings allow cookies

---

## Network Issues

### Issue: "Connection Refused" or "Cannot Connect to Server"

**Solutions:**

1. **Verify Flask is Running**:
   - Check terminal for "Running on..."
   - If not, run: `python app.py`

2. **Check Correct URL**:
   - Use: `http://localhost:5000`
   - Not: `https://localhost:5000`
   - Not: `http://127.0.0.1:5000` (sometimes)

3. **Firewall Block**:
   - Windows: Allow Python in Firewall
   - macOS: Security & Privacy → Allow app

4. **Port Issues**:
   - Make sure port 5000 is free
   - Or use different port (8000, 3000, etc.)

---

## Getting Help

If none of these solutions work:

1. **Check the Terminal Output**:
   - Look for error messages
   - Copy the full error text

2. **Check Browser Console** (F12):
   - Right-click → Inspect
   - Console tab for errors

3. **Review Log Files**:
   - Check `app.log` if it exists

4. **Try Fresh Install**:
   ```bash
   deactivate
   rmdir /s venv  # Windows: or rm -rf venv
   python -m venv venv
   venv\Scripts\activate  # or source venv/bin/activate
   pip install -r requirements.txt
   python app.py
   ```

5. **Check Versions**:
   ```bash
   python --version
   pip list
   ```

6. **Contact Support**:
   - Share error message, OS, Python version
   - Steps you took before error occurred
   - Contents of terminal output

---

**Remember**: Most issues can be solved by:
1. Checking console for error messages
2. Restarting the application
3. Clearing cache/session
4. Reinstalling dependencies

Good luck! 🍀
