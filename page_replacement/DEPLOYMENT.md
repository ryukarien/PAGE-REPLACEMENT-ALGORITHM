# Production Deployment Guide

## Overview
This guide covers deploying the Page Replacement Simulator to a production environment.

## Pre-Production Checklist

- [ ] All tests passing (`python test_algorithms.py`)
- [ ] No debug output in code
- [ ] Error handling comprehensive
- [ ] Documentation complete
- [ ] Security review done
- [ ] Performance tested

## Method 1: Windows IIS Deployment

### Prerequisites
- IIS (Internet Information Services) installed
- Python CGI module enabled
- FastCGI module installed

### Steps

1. **Install WinPython or Python for Windows**
   ```powershell
   # Ensure Python is in PATH
   python --version
   ```

2. **Install Dependencies**
   ```powershell
   pip install -r requirements.txt
   # For production, also install:
   pip install gunicorn waitress
   ```

3. **Create IIS Application Pool**
   - Open IIS Manager
   - Create new Application Pool
   - Set to .NET CLR version 4.0
   - Set Pipeline mode to Integrated

4. **Configure CGI Handler**
   - In IIS, add FastCGI module
   - Map .py extension to Python interpreter

5. **Deploy Files**
   ```
   Copy all files to:
   C:\inetpub\wwwroot\page_replacement\
   ```

## Method 2: Windows Service (Recommended)

### Using NSSM (NonSucker Service Manager)

1. **Download NSSM**
   ```powershell
   # Download from: https://nssm.cc/
   # Extract to: C:\nssm-2.24\win64\
   ```

2. **Install as Service**
   ```powershell
   cd C:\nssm-2.24\win64\
   .\nssm install PageReplacementSimulator `
     "C:\Python39\python.exe" `
     "C:\path\to\app.py"
   ```

3. **Start Service**
   ```powershell
   net start PageReplacementSimulator
   ```

4. **Get Status**
   ```powershell
   .\nssm status PageReplacementSimulator
   ```

5. **Stop Service**
   ```powershell
   net stop PageReplacementSimulator
   ```

## Method 3: Docker Deployment

### Create Dockerfile

```dockerfile
FROM python:3.10-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

EXPOSE 5000

ENV FLASK_APP=app.py
ENV PYTHONUNBUFFERED=1

CMD ["python", "-m", "flask", "run", "--host=0.0.0.0"]
```

### Build and Run

```bash
# Build image
docker build -t page-replacement:latest .

# Run container
docker run -p 5000:5000 --name page_sim page-replacement:latest

# Run in background
docker run -d -p 5000:5000 --name page_sim page-replacement:latest
```

## Method 4: Cloud Deployment

### Heroku Deployment

1. **Create Procfile**
   ```
   web: gunicorn app:app
   ```

2. **Create runtime.txt**
   ```
   python-3.10.7
   ```

3. **Deploy**
   ```powershell
   heroku login
   heroku create page-replacement-sim
   git push heroku main
   heroku open
   ```

### AWS Elastic Beanstalk

```powershell
# Install EB CLI
pip install awsebcli

# Initialize
eb init -p python-3.10

# Create environment
eb create prod

# Deploy
git push
eb deploy

# Open
eb open
```

## Performance Optimization

### 1. Enable Caching
```python
# In app.py
from flask_caching import Cache

cache = Cache(app, config={'CACHE_TYPE': 'simple'})

@app.route('/api/algorithms', methods=['GET'])
@cache.cached(timeout=3600)
def get_algorithms():
    # ...
```

### 2. Use Gunicorn Workers
```bash
gunicorn -w 4 --worker-class sync app:app
# Or for async:
pip install gevent
gunicorn -w 4 --worker-class gevent app:app
```

### 3. Enable GZIP Compression
```python
from flask_compress import Compress
Compress(app)
```

### 4. Static File Optimization
```python
@app.after_request
def add_header(response):
    response.cache_control.max_age = 3600
    return response
```

## Security Hardening

### 1. HTTPS/SSL
```python
# Use SSL context
from ssl import SSLContext
ssl_context = SSLContext()
ssl_context.load_cert_chain('cert.pem', 'key.pem')
app.run(ssl_context=ssl_context)
```

### 2. CORS Configuration
```python
from flask_cors import CORS
# Only allow specific origins
CORS(app, resources={
    r"/api/*": {
        "origins": ["www.example.com", "example.com"]
    }
})
```

### 3. Rate Limiting
```python
from flask_limiter import Limiter
from flask_limiter.util import get_remote_address

limiter = Limiter(app, key_func=get_remote_address)

@app.route('/api/simulate', methods=['POST'])
@limiter.limit("100 per hour")
def simulate():
    # ...
```

### 4. Input Validation
```python
# Already implemented in app.py
# Validate all inputs from users
```

## Monitoring & Logging

### 1. Setup Logging
```python
import logging
from logging.handlers import RotatingFileHandler

if not app.debug:
    handler = RotatingFileHandler('page_replacement.log', 
                                  maxBytes=10000000, backupCount=10)
    handler.setLevel(logging.INFO)
    app.logger.addHandler(handler)
```

### 2. Error Tracking (Sentry)
```python
import sentry_sdk
from sentry_sdk.integrations.flask import FlaskIntegration

sentry_sdk.init(
    dsn="YOUR_SENTRY_DSN",
    integrations=[FlaskIntegration()]
)
```

### 3. Monitor Metrics
```python
# Use Prometheus
from prometheus_client import Counter, generate_latest

simulation_count = Counter('simulations_total', 'Total simulations')

@app.route('/api/simulate', methods=['POST'])
def simulate():
    simulation_count.inc()
    # ...
```

## Backup & Recovery

### Backup Strategy
```powershell
# Daily backup script
$source = "C:\page_replacement"
$destination = "\\backup\page_replacement_$(Get-Date -f yyyy-MM-dd)"
Copy-Item -Path $source -Destination $destination -Recurse
```

### Data Recovery
- Keep version control repository synchronized
- Store database backups separately
- Test restore procedures regularly

## Production Checklist

- [ ] Set `DEBUG = False` in app.py
- [ ] Use strong SECRET_KEY
- [ ] Enable HTTPS/SSL
- [ ] Setup logging and monitoring
- [ ] Configure rate limiting
- [ ] Implement backup strategy
- [ ] Setup health checks
- [ ] Document deployment
- [ ] Create runbooks
- [ ] Test failover procedures

## Troubleshooting

### Service Won't Start
```powershell
# Check logs
Get-EventLog -LogName System | Where-Object {$_.Source -like "*nssm*"}

# Check port
netstat -ano | findstr :5000
```

### High Memory Usage
- Reduce worker count
- Implement request size limits
- Enable garbage collection

### Slow Performance
- Profile with: `python -m cProfile app.py`
- Check database queries
- Optimize algorithms if needed

## References
- [Gunicorn Documentation](https://gunicorn.org/)
- [Docker Deployment](https://docs.docker.com/)
- [Heroku Python Support](https://devcenter.heroku.com/articles/python)
- [AWS Elastic Beanstalk](https://docs.aws.amazon.com/elasticbeanstalk/)

---

**Last Updated**: March 2026
