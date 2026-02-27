# Quick Start Guide - Windows

## 5-Minute Setup

### 1. Open PowerShell in VS Code
- Press `Ctrl + ~` in VS Code to open the terminal
- Ensure you're in the `symptom-chatbot` directory

### 2. Create Virtual Environment
```powershell
python -m venv venv
venv\Scripts\activate
```

You should see `(venv)` at the start of your terminal line.

### 3. Install Dependencies
```powershell
pip install -r requirements.txt
```

**⏱️ First time may take 3-5 minutes** (downloading the AI model).

### 4. Configure Environment
```powershell
Copy-Item .env.example .env
```

Edit the `.env` file and change `SECRET_KEY` if needed.

### 5. Run the Application
```powershell
python app.py
```

Wait for the output:
```
WARNING in werkzeug: * Running on http://127.0.0.1:5000
```

### 6. Open in Browser
Click the link or open: http://localhost:5000

---

## Common Commands

### Activate Virtual Environment (every session)
```powershell
venv\Scripts\activate
```

### Deactivate Virtual Environment
```powershell
deactivate
```

### Update Dependencies
```powershell
pip install --upgrade -r requirements.txt
```

### Check Python Version
```powershell
python --version
```

### Check Installed Packages
```powershell
pip list
```

---

## Stop the Application
Press `Ctrl + C` in the terminal.

---

## Next Steps

1. Read the full README.md for detailed documentation
2. Try different symptoms in the chat interface
3. Explore the code in `app.py` to understand the model
4. Customize styling in `static/style.css`

## Troubleshooting

**"Command not recognized"**
- Make sure virtual environment is activated: `venv\Scripts\activate`

**"Port 5000 is already in use"**
- Stop the application: `Ctrl + C`
- Or change port in `app.py`: `app.run(debug=True, port=8000)`

**"Module not found"**
- Activate virtual environment and run: `pip install -r requirements.txt`

---

Happy coding! 🎉
