# Installation Guide

## System Requirements

### Minimum Requirements
- **OS**: Windows 10+, macOS 10.15+, or Linux (Ubuntu 18.04+)
- **Python**: 3.8 or higher
- **RAM**: 4 GB (8 GB recommended)
- **Disk Space**: 5 GB (for Python, dependencies, and AI model)
- **Internet**: Required for first run (to download the AI model)

### Recommended Setup
- **OS**: Windows 11, macOS 12+, or Ubuntu 20.04+
- **Python**: 3.10 or 3.11
- **RAM**: 8 GB or more
- **GPU**: NVIDIA GPU with CUDA support for faster inference (optional)

## Step-by-Step Installation

### 1. Install Python

#### Windows
1. Download Python from [python.org](https://www.python.org/downloads/)
2. Run the installer
3. **IMPORTANT**: Check "Add Python to PATH"
4. Click "Install Now" or customize as needed
5. Verify installation:
   ```powershell
   python --version
   ```

#### macOS
```bash
# Using Homebrew (recommended)
brew install python3

# Or download from python.org
# Then verify:
python3 --version
```

#### Linux (Ubuntu/Debian)
```bash
sudo apt update
sudo apt install python3 python3-venv python3-pip
python3 --version
```

### 2. Clone/Copy Project Files

#### Using Git
```bash
git clone <your-repo-url>
cd symptom-chatbot
```

#### Or manually copy the files
Copy all project files to your desired directory.

### 3. Create Python Virtual Environment

#### Windows (PowerShell or Command Prompt)
```powershell
python -m venv venv
venv\Scripts\activate
```

#### macOS/Linux (Terminal)
```bash
python3 -m venv venv
source venv/bin/activate
```

**Note**: Your terminal prompt should now show `(venv)` at the start.

### 4. Upgrade pip

#### All Platforms
```bash
python -m pip install --upgrade pip
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

**First-time note**: This step will download the transformer model (~1.6 GB), which may take several minutes.

#### Optional: Pre-download the Model

If you want to download the model separately:
```bash
python -c "from transformers import AutoTokenizer, AutoModelForSequenceClassification; AutoTokenizer.from_pretrained('facebook/bart-large-mnli'); AutoModelForSequenceClassification.from_pretrained('facebook/bart-large-mnli')"
```

### 6. Configure Environment Variables

```bash
# Copy the example .env file
cp .env.example .env

# On Windows (PowerShell)
Copy-Item .env.example .env

# Edit .env and change SECRET_KEY to something unique
# Example:
# SECRET_KEY=my-custom-secret-key
```

### 7. Test Installation

```bash
python app.py
```

You should see:
```
WARNING in werkzeug: * Running on http://127.0.0.1:5000
```

## Easy Startup Scripts

After installation, you can use these scripts to start the app:

### Windows
Double-click `run.bat` or:
```powershell
.\run.bat
```

### macOS/Linux
```bash
chmod +x run.sh
./run.sh
```

## Validating Installation

### Check Python Installation
```powershell
python --version
python -c "import sys; print(sys.executable)"
```

### Check Virtual Environment
```powershell
# Should show path to venv Python
where python

# Or on Linux/Mac
which python
```

### Check Key Packages
```powershell
python -c "import flask, torch, transformers; print('All packages installed!')"
```

### Check GPU Support (Optional)
```powershell
python -c "import torch; print(f'CUDA available: {torch.cuda.is_available()}')"
```

## Troubleshooting Installation

### "Python is not recognized"
**Solution**: 
1. Reinstall Python and check "Add Python to PATH"
2. Restart terminal/IDE
3. Use full path: `C:\Users\YourName\AppData\Local\Programs\Python\Python311\python.exe`

### "pip: command not found"
**Solution**:
```bash
python -m pip install --upgrade pip
```

### Virtual Environment Not Activating
**Windows**:
```powershell
# Try using the full path
C:\path\to\venv\Scripts\activate.bat

# Or if using PowerShell, enable script execution
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

**macOS/Linux**:
```bash
# Make sure you're in the project directory
source ./venv/bin/activate
```

### "Permission denied" on .sh file
**Solution**:
```bash
chmod +x run.sh
./run.sh
```

### ModuleNotFoundError: No module named 'flask'
**Solution**:
1. Ensure virtual environment is activated (should see `(venv)`)
2. Reinstall dependencies:
   ```bash
   pip install -r requirements.txt
   ```

### CUDA Out of Memory
**Solution**: Edit `app.py` and change:
```python
device = -1  # Force CPU usage instead of GPU
```

### Model Download Fails
**Solution**: Try pre-downloading:
```bash
python -c "from transformers import pipeline; pipeline('zero-shot-classification', model='facebook/bart-large-mnli')"
```

Or use a smaller model by editing `app.py`:
```python
classifier = pipeline(
    "zero-shot-classification",
    model="distilbert-base-uncased",  # Smaller model
    device=device
)
```

### Port 5000 Already in Use
**Solution**: Change port in `app.py`:
```python
if __name__ == '__main__':
    app.run(debug=True, port=8000)  # Use different port
```

## Advanced Installation

### Using Conda (Alternative)

```bash
# Create conda environment
conda create -n symptom-chatbot python=3.10

# Activate environment
conda activate symptom-chatbot

# Install dependencies
pip install -r requirements.txt
```

### Docker Installation

Create `Dockerfile`:
```dockerfile
FROM python:3.10-slim

WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .

CMD ["python", "app.py"]
```

Build and run:
```bash
docker build -t symptom-chatbot .
docker run -p 5000:5000 symptom-chatbot
```

### GPU Support (NVIDIA CUDA)

Install NVIDIA drivers and CUDA toolkit first, then:
```bash
# Uninstall CPU torch
pip uninstall torch torchvision torchaudio

# Install GPU version
pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cu118
```

## Next Steps

1. **Read the README.md** for full documentation
2. **Check QUICKSTART.md** for quick commands
3. **Explore the code** to understand the architecture
4. **Customize styling** in `static/style.css`
5. **Modify configs** in `config.py` and `.env`

## Getting Help

- Check the Troubleshooting section above
- Review error messages in the terminal
- Check browser console (F12) for frontend errors
- Visit Flask documentation: https://flask.palletsprojects.com/
- Visit Hugging Face documentation: https://huggingface.co/docs

## Uninstall

To remove everything (keep data):
```bash
# Deactivate virtual environment
deactivate

# Remove virtual environment
# Windows: rmdir /s venv
# macOS/Linux: rm -rf venv
```

---

Happy installing! 🎉
