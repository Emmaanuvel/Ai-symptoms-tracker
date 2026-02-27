# Testing & Deployment Guide

## Local Testing

### 1. Start the Application

**Windows (easiest)**:
```powershell
.\run.bat
```

**Manual (all platforms)**:
```bash
# Activate virtual environment
# Windows:
venv\Scripts\activate
# macOS/Linux:
source venv/bin/activate

# Run Flask
python app.py
```

### 2. Test in Browser

Navigate to: **http://localhost:5000**

### 3. Test Cases

#### Test Case 1: Basic Symptom Analysis
- **Input**: "I have a headache and fever"
- **Expected**: Shows possible conditions and recommendations
- **Status**: ✓ Pass/✗ Fail

#### Test Case 2: Detailed Symptoms
- **Input**: "severe headache, high fever (103°F), body aches, and fatigue for 3 days"
- **Expected**: Specific recommendations, higher confidence scores
- **Status**: ✓ Pass/✗ Fail

#### Test Case 3: Empty Input
- **Input**: (submit without typing)
- **Expected**: "Please enter your symptoms" warning
- **Status**: ✓ Pass/✗ Fail

#### Test Case 4: Too Short Input
- **Input**: "sick"
- **Expected**: "Please provide more details" warning
- **Status**: ✓ Pass/✗ Fail

#### Test Case 5: Chat History
- **Action**: Type 2-3 messages, then click Clear
- **Expected**: All messages deleted, welcome message reappears
- **Status**: ✓ Pass/✗ Fail

#### Test Case 6: Responsive Design
- **Action**: Resize browser window (test at 480px, 768px, 1024px widths)
- **Expected**: UI adapts properly, no layout issues
- **Status**: ✓ Pass/✗ Fail

#### Test Case 7: Session Persistence
- **Action**: Add messages, refresh page (F5)
- **Expected**: Messages reappear from session
- **Status**: ✓ Pass/✗ Fail

#### Test Case 8: Loading Indicator
- **Action**: Submit a message
- **Expected**: Loading spinner appears while processing
- **Status**: ✓ Pass/✗ Fail

## Manual API Testing

### Using curl (Command Line)

Test the `/api/chat` endpoint:
```bash
curl -X POST http://localhost:5000/api/chat \
  -H "Content-Type: application/json" \
  -d '{"message": "I have a headache and fever"}'
```

### Using Postman

1. Download [Postman](https://www.postman.com/downloads/)
2. Create new POST request
3. URL: `http://localhost:5000/api/chat`
4. Headers: `Content-Type: application/json`
5. Body (raw):
   ```json
   {
     "message": "I have symptoms of flu"
   }
   ```

### Using Python

```python
import requests

response = requests.post(
    'http://localhost:5000/api/chat',
    json={'message': 'I have a fever and cough'}
)
print(response.json())
```

## Performance Testing

### Check Response Time

```python
import requests
import time

start = time.time()
response = requests.post(
    'http://localhost:5000/api/chat',
    json={'message': 'I have a headache'}
)
elapsed = time.time() - start

print(f"Response time: {elapsed:.2f} seconds")
```

### Monitor CPU/Memory Usage

**Windows**:
```powershell
# Open Task Manager
Get-Process python | Select-Object ProcessName, CPU, WorkingSet
```

**macOS**:
```bash
top -p $(pgrep -f "python app.py")
```

**Linux**:
```bash
ps aux | grep python
```

## Browser Developer Tools

Press **F12** to open Developer Tools:

### Network Tab
- Monitor API requests to `/api/chat`
- Check response times
- Verify JSON responses

### Console Tab
- Check for JavaScript errors
- Monitor WebSocket connections
- Check alert notifications

### Application Tab
- View session data
- Check local/session storage

## Production Deployment

### Using Gunicorn (Recommended)

1. Install Gunicorn:
   ```bash
   pip install gunicorn
   ```

2. Run with 4 workers:
   ```bash
   gunicorn -w 4 -b 0.0.0.0:5000 app:app
   ```

3. For production, add `.env` settings:
   ```
   FLASK_ENV=production
   FLASK_DEBUG=False
   ```

### Using Waitress (Windows-friendly)

```bash
pip install waitress
waitress-serve --port=5000 app:app
```

### Docker Deployment

1. Build image:
   ```bash
   docker build -t symptom-chatbot .
   ```

2. Run container:
   ```bash
   docker run -p 5000:5000 symptom-chatbot
   ```

### Cloud Deployment

#### Heroku
```bash
# Install Heroku CLI
# Create Procfile
echo "web: gunicorn app:app" > Procfile

# Deploy
heroku create your-app-name
git push heroku main
```

#### AWS
Use AWS Elastic Beanstalk:
```bash
eb init -p python-3.10 symptom-chatbot
eb create
eb deploy
```

#### Google Cloud
```bash
gcloud app deploy
```

## Security Checklist

- [ ] Change SECRET_KEY in `.env`
- [ ] Set FLASK_DEBUG=False in production
- [ ] Use HTTPS in production
- [ ] Implement rate limiting
- [ ] Validate all user inputs
- [ ] Use secure session cookies
- [ ] Keep dependencies updated
- [ ] Use environment variables for secrets
- [ ] Implement logging and monitoring

## Performance Optimization

### Model Optimization

Use a smaller, faster model:
```python
classifier = pipeline(
    "zero-shot-classification",
    model="distilbert-base-uncased",  # Smaller model
    device=device
)
```

### Caching Results

```python
from flask_caching import Cache

cache = Cache(app, config={'CACHE_TYPE': 'simple'})

@app.route('/api/chat', methods=['POST'])
@cache.cached(timeout=300, query_string=True)
def chat():
    # Your code here
```

### Async Processing

Use Celery for long-running tasks:
```bash
pip install celery redis
```

## Monitoring & Logging

### Enable Logging

```python
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

logger.info(f"User input: {user_message}")
logger.error(f"Model error: {str(e)}")
```

### Log Rotation

```python
from logging.handlers import RotatingFileHandler

handler = RotatingFileHandler(
    'app.log',
    maxBytes=10000000,
    backupCount=10
)
app.logger.addHandler(handler)
```

## Troubleshooting Deployment

### Application Won't Start
1. Check logs: `heroku logs --tail`
2. Verify dependencies: `pip list`
3. Test locally first

### High Response Times
1. Check GPU usage
2. Reduce model size
3. Implement caching
4. Add more workers

### Memory Issues
1. Use smaller model
2. Limit concurrent requests
3. Clear old sessions
4. Monitor with `top` or Task Manager

## Load Testing

Using Apache Bench:
```bash
ab -n 100 -c 10 http://localhost:5000/
```

Using Locust:
```bash
pip install locust

# Create locustfile.py
# Run: locust -f locustfile.py
```

---

Happy testing and deploying! 🚀
