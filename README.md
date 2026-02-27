# 🏥 AI-Powered Symptom Analysis Chatbot

A modern web application that uses Transformer-based NLP models to analyze patient-reported symptoms and provide insights about possible health conditions. Built with Flask backend and a responsive web interface.

## Features

✨ **Key Features**
- **AI-Powered Analysis**: Uses Facebook's BART model for zero-shot classification of symptoms
- **Interactive Chat Interface**: Modern, responsive chat UI with real-time messaging
- **Health Recommendations**: Provides actionable suggestions based on detected symptoms
- **Session Management**: Stores chat history in browser session
- **Responsive Design**: Works seamlessly on desktop, tablet, and mobile devices
- **Medical Disclaimer**: Prominent disclaimer to ensure users understand limitations

## ⚠️ Important Disclaimer

**THIS APPLICATION PROVIDES GENERAL HEALTH INFORMATION ONLY**

This AI chatbot is **NOT** a substitute for:
- Professional medical diagnosis
- Medical advice from qualified healthcare professionals
- Emergency medical care

Always consult qualified healthcare professionals for:
- Accurate diagnosis of symptoms
- Treatment recommendations
- Emergency situations

## Project Structure

```
symptom-chatbot/
├── app.py                 # Flask backend application
├── requirements.txt       # Python dependencies
├── .env.example          # Environment variables template
├── templates/
│   └── index.html        # Main chat interface
├── static/
│   ├── style.css         # Modern styling
│   └── script.js         # Frontend logic
└── README.md             # This file
```

## Installation & Setup

### Prerequisites

- **Python 3.8+** (recommended: 3.10 or higher)
- **pip** (Python package manager)
- **4GB+ RAM** (for running transformer models)
- **~3GB disk space** (for downloading transformer model)

### Step 1: Clone/Create the Project

If you haven't already, copy all files to your workspace:
```bash
cd c:\Users\Emmanuvel E\chat\symptom-chatbot
```

### Step 2: Create a Python Virtual Environment

**On Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

**On macOS/Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

**Note:** The first installation will download the BART model (~1.6 GB). This may take several minutes depending on your internet connection.

### Step 4: Configure Environment Variables

1. Copy `.env.example` to `.env`:
   ```bash
   cp .env.example .env
   ```

2. Edit `.env` and change the SECRET_KEY:
   ```
   SECRET_KEY=your-unique-secret-key-here
   ```

### Step 5: Run the Application

```bash
python app.py
```

You should see output like:
```
WARNING in werkzeug: * Running on http://127.0.0.1:5000
* Press CTRL+C to shutdown
```

### Step 6: Access the Application

Open your browser and go to:
```
http://localhost:5000
```

## Usage Guide

### Describing Symptoms

For best results, be specific about your symptoms:

**Good example:**
```
I've had a headache, fever (101°F), and body aches for 2 days. 
No cough or nausea.
```

**Less helpful:**
```
I don't feel well
```

### Understanding the Response

The AI provides:
1. **Possible Conditions**: Top matching conditions with confidence scores
2. **Recommendations**: Specific advice for detected symptoms
3. **Disclaimer**: Reminder to consult healthcare professionals

### Chat History

- Chat history is stored in your browser session
- Use the "Clear" button to delete all messages
- Clearing history cannot be undone

## Technical Stack

### Backend
- **Flask 3.0.0**: Lightweight Python web framework
- **Transformers 4.36.2**: Hugging Face library for NLP models
- **PyTorch 2.1.2**: Deep learning framework
- **Python 3.8+**: Programming language

### Frontend
- **HTML5**: Semantic markup
- **CSS3**: Modern responsive styling
- **Vanilla JavaScript**: Interactive features
- **No third-party JavaScript libraries**: Lightweight and fast

### AI Model
- **facebook/bart-large-mnli**: Pre-trained BART model for zero-shot classification
- Automatically downloads on first run (~1.6 GB)
- Supports CPU and GPU acceleration

## Configuration

### Performance Optimization

**For CPU-only systems:**
```python
# Automatically detected - no changes needed
```

**For GPU acceleration (CUDA):**
```python
# Automatically detected if NVIDIA GPU is available
```

**Disable GPU and force CPU:**
Edit `app.py` and change:
```python
device = -1  # Force CPU
```

### Memory Settings

If you have memory constraints:

1. Use a smaller model by modifying `app.py`:
   ```python
   classifier = pipeline(
       "zero-shot-classification",
       model="facebook/bart-large-mnli",  # Change to different model
       device=device
   )
   ```

2. Reduce max text length in `.env`:
   ```
   MAX_TEXT_LENGTH=300
   ```

## Troubleshooting

### Issue: "ModuleNotFoundError: No module named 'transformers'"

**Solution:**
```bash
pip install -r requirements.txt
```

Ensure your virtual environment is activated.

### Issue: "CUDA out of memory" or "RuntimeError: CUDA out of memory"

**Solution:** Force CPU usage by editing `app.py`:
```python
device = -1  # Use CPU instead of GPU
```

### Issue: Model download is very slow

**Solution:** The first run downloads the model (~1.6 GB). This is normal and only happens once.

**Alternative:** Pre-download the model:
```python
from transformers import AutoTokenizer, AutoModelForSequenceClassification
AutoTokenizer.from_pretrained("facebook/bart-large-mnli")
AutoModelForSequenceClassification.from_pretrained("facebook/bart-large-mnli")
```

### Issue: Port 5000 already in use

**Solution:** Change the port in `app.py`:
```python
if __name__ == '__main__':
    app.run(debug=True, port=8000)  # Use different port
```

### Issue: CORS or connection errors

**Solution:**
1. Ensure Flask is running
2. Check if using correct URL (http://localhost:5000)
3. Check browser console for specific errors (F12)

## API Documentation

### POST /api/chat
Send user symptoms and get AI analysis.

**Request:**
```json
{
  "message": "I have a headache and fever"
}
```

**Response:**
```json
{
  "user_message": "I have a headache and fever",
  "ai_response": "**Possible Conditions...**",
  "analysis": {
    "conditions": [
      {"name": "flu", "confidence": 45.3},
      {"name": "common cold", "confidence": 38.2}
    ],
    "suggestions": [
      "Based on your symptoms, flu is a possibility.",
      "For headache: Drink water, rest in a dark room...",
      "..."
    ],
    "disclaimer": true
  }
}
```

### GET /api/history
Retrieve chat history from current session.

**Response:**
```json
{
  "history": [
    {
      "timestamp": "2026-02-28T...",
      "user": "...",
      "ai": "...",
      "analysis": {...}
    }
  ]
}
```

### POST /api/clear-history
Clear all chat history.

**Response:**
```json
{
  "success": true
}
```

## Development Notes

### Adding More Conditions

Edit the `CONDITION_CANDIDATES` list in `app.py`:
```python
CONDITION_CANDIDATES = [
    "common cold",
    "flu",
    "allergies",
    # Add more conditions here
]
```

### Adding Symptom Remedies

Edit the `SYMPTOM_REMEDIES` dict in `app.py`:
```python
SYMPTOM_REMEDIES = {
    "headache": "Your remedy here",
    "fever": "Your remedy here",
    # Add more symptoms here
}
```

### Custom Styling

Modify `static/style.css` to change colors, fonts, or layout. CSS variables are at the top for easy customization:
```css
:root {
    --primary-color: #4f46e5;
    --secondary-color: #06b6d4;
    /* ... more variables ... */
}
```

## Security Considerations

Before deploying to production:

1. **Change SECRET_KEY** in `.env`:
   ```bash
   # Generate a secure key
   python -c "import secrets; print(secrets.token_hex(32))"
   ```

2. **Set FLASK_ENV to 'production'**:
   ```
   FLASK_ENV=production
   FLASK_DEBUG=False
   ```

3. **Use HTTPS** in production

4. **Implement proper authentication** if needed

5. **Validate and sanitize user input** (already partially done)

6. **Rate limit API endpoints**

7. **Use environment variables** for sensitive data

## Performance Optimization

### For Large-Scale Deployment

1. **Use a production WSGI server:**
   ```bash
   pip install gunicorn
   gunicorn -w 4 -b 0.0.0.0:5000 app:app
   ```

2. **Implement caching:**
   ```bash
   pip install Flask-Caching
   ```

3. **Use a database** instead of session storage:
   ```bash
   pip install SQLAlchemy Flask-SQLAlchemy
   ```

4. **Implement background tasks:**
   ```bash
   pip install Celery
   ```

## Future Enhancements

- [ ] User authentication and persistent storage
- [ ] Database integration (PostgreSQL/MongoDB)
- [ ] Advanced symptom severity scoring
- [ ] Integration with real medical APIs
- [ ] Multi-language support
- [ ] Mobile app version
- [ ] Export medical history as PDF
- [ ] Integration with health wearables
- [ ] Fine-tuned model on medical data
- [ ] Real-time symptom tracking

## License

This project is provided as-is for educational purposes.

## Disclaimer

This application is for informational purposes only. It is NOT a medical diagnostic tool and should NOT be used for self-diagnosis. Always consult qualified healthcare professionals for medical advice.

## Support

For issues or questions:
1. Check the Troubleshooting section
2. Review the code comments
3. Check the browser console for errors

---

**Last Updated:** February 28, 2026

**Happy coding and stay healthy! 🏥**
