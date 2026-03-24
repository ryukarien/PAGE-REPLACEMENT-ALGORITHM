# Page Replacement Simulator - File Reference Guide

## 📋 Complete File Listing

### Root Directory Files (d:\page_replacement\)

| File | Purpose | Size | Status |
|------|---------|------|--------|
| [app.py](app.py) | Flask web server - **START HERE** | ~2.5 KB | ✅ Ready |
| [algorithms.py](algorithms.py) | Core algorithm implementations (5 algorithms) | ~8.5 KB | ✅ Tested |
| [requirements.txt](requirements.txt) | Python dependencies | <1 KB | ✅ Complete |
| [test_algorithms.py](test_algorithms.py) | Test suite (30+ tests) | ~11 KB | ✅ All Pass |
| [test_cases.py](test_cases.py) | Test case library and examples | ~4.5 KB | ✅ Ready |

### Documentation Files

| File | Purpose | Read For |
|------|---------|----------|
| [PROJECT_SUMMARY.md](PROJECT_SUMMARY.md) | **Overview & completion status** | Quick overview |
| [QUICKSTART.md](QUICKSTART.md) | **5-minute setup guide** | Quick setup |
| [README.md](README.md) | **Complete documentation** | Full details |
| [DEPLOYMENT.md](DEPLOYMENT.md) | Production deployment options | Going live |

### Frontend Files (templates/)

| File | Purpose | Type |
|------|---------|------|
| [templates/index.html](templates/index.html) | Web interface markup | HTML |

### Frontend Files (static/)

| File | Purpose | Size |
|------|---------|------|
| [static/style.css](static/style.css) | Monochrome styling & layout | ~12 KB |
| [static/script.js](static/script.js) | Frontend interactivity | ~8 KB |

### System Files

| File | Purpose |
|------|---------|
| .gitignore | Git ignore configuration |
| __pycache__/ | Python cache (auto-generated) |

---

## 🎯 Quick Navigation Guide

### To Get Started Immediately
1. Read: [QUICKSTART.md](QUICKSTART.md) (2 minutes)
2. Run: `pip install -r requirements.txt`
3. Run: `python app.py`
4. Visit: http://localhost:5000

### To Understand the Project
1. Read: [PROJECT_SUMMARY.md](PROJECT_SUMMARY.md) (overview)
2. Read: [README.md](README.md) (complete details)
3. Review: [test_cases.py](test_cases.py) (examples)

### To Run Tests
1. Run: `python test_algorithms.py`
2. Check output for all test results
3. Review: [test_cases.py](test_cases.py) for test definitions

### To Deploy to Production
1. Review: [DEPLOYMENT.md](DEPLOYMENT.md)
2. Choose deployment method (Windows Service, Docker, Cloud)
3. Follow specific instructions

---

## 📊 File Statistics

```
Total Files:        13
Python Files:       3 core + 2 test = 5
HTML/CSS/JS Files:  3
Documentation:      4
Config Files:       1

Lines of Code:
  - algorithms.py:  ~350 lines
  - app.py:         ~80 lines
  - script.js:      ~250 lines
  - style.css:      ~500 lines
  - test_suite:     ~400 lines

Total Size:         ~65 KB (excluding cache)
```

---

## 🔗 File Dependencies

```
app.py (Flask Server)
├── algorithms.py (Algorithm implementations)
├── templates/index.html (Web interface)
│   └── static/style.css (Styling)
│   └── static/script.js (Frontend interactivity)
└── requirements.txt (Dependencies)

test_algorithms.py (Test Suite)
├── algorithms.py (Algorithms to test)
└── test_cases.py (Test definitions)
```

---

## 🚀 Execution Flow

### Starting the Application
```
User runs: python app.py
    ↓
Flask server starts (port 5000)
    ↓
User opens browser → http://localhost:5000
    ↓
index.html loads with style.css + script.js
    ↓
User selects algorithm + inputs data
    ↓
script.js calls /api/simulate endpoint
    ↓
app.py receives request
    ↓
algorithms.py executes selected algorithm
    ↓
Results sent back to browser
    ↓
script.js displays results in real-time
```

---

## 🧪 Running Tests

```
User runs: python test_algorithms.py
    ↓
Imports algorithms.py & test_cases.py
    ↓
Creates simulator instances for each algorithm
    ↓
Runs multiple test cases per algorithm
    ↓
Compares output with expected results
    ↓
Prints detailed results to console
    ↓
Returns exit code 0 (success) or 1 (failure)
```

---

## 📝 Code Organization

### algorithms.py Structure
```
PageReplacementSimulator (Base Class)
├── FIFOSimulator
├── LRUSimulator
├── MRUSimulator
├── OPTIMALSimulator
├── SecondChanceSimulator
└── run_simulation() function
```

### app.py Structure
```
Flask Application
├── Index route (/)
├── API route (/api/simulate) POST
├── API route (/api/algorithms) GET
└── Error handlers
```

### script.js Structure
```
DOM Element Setup
├── Event Listener Initialization
├── Input Validation
├── API Communication
├── Result Display
└── Export Functionality
```

---

## 🔐 Security Features by File

### app.py
- ✅ Input validation for all API requests
- ✅ Error handling with user-friendly messages
- ✅ CORS configuration
- ✅ Type checking

### script.js
- ✅ Client-side input validation
- ✅ XSS protection (innerText vs innerHTML)
- ✅ Safe API calls with error handling
- ✅ Data sanitization

### algorithms.py
- ✅ Bounds checking
- ✅ Type validation
- ✅ Safe list operations

---

## 🎨 UI Components by File

### style.css Contains:
- Global color scheme (monochrome)
- Layout structure
- Component styles:
  - Header & Footer
  - Control Panel
  - Metrics Display
  - Data Tables
  - Buttons & Forms
- Responsive design (mobile, tablet, desktop)
- Print styles

### index.html Contains:
- Semantic HTML structure
- Form inputs & controls
- Results display areas
- Metrics cards
- Data table placeholder
- JavaScript integration

### script.js Contains:
- DOM manipulation
- Event handling
- API communication
- Form validation
- Result rendering
- Export functionality

---

## 🧩 Adding New Features

### To Add a New Algorithm:
1. Edit `algorithms.py` - Create new class
2. Edit `app.py` - Add to HTML dropdown (optional)
3. Edit `test_algorithms.py` - Add tests
4. Edit `test_cases.py` - Document expected behavior

### To Modify UI:
1. Edit `index.html` - Change structure
2. Edit `style.css` - Update styles
3. Edit `script.js` - Update display logic

### To Change API:
1. Edit `app.py` - Modify endpoints
2. Edit `script.js` - Update API calls
3. Update `README.md` - Document changes

---

## 📦 Dependency Tree

```
requirements.txt (Install with: pip install -r requirements.txt)
├── Flask 2.3.3
│   └── Werkzeug 2.3.7
└── Flask-CORS 4.0.0

No other dependencies required!
Minimal footprint, maximum compatibility.
```

---

## ✅ Verification Checklist

Before starting, verify all files exist:

```powershell
# Check main files
Test-Path "d:\page_replacement\app.py"           # Should be True
Test-Path "d:\page_replacement\algorithms.py"    # Should be True
Test-Path "d:\page_replacement\requirements.txt" # Should be True

# Check templates
Test-Path "d:\page_replacement\templates\index.html"  # Should be True

# Check static files
Test-Path "d:\page_replacement\static\style.css"  # Should be True
Test-Path "d:\page_replacement\static\script.js"  # Should be True

# Check documentation
Test-Path "d:\page_replacement\README.md"         # Should be True
Test-Path "d:\page_replacement\QUICKSTART.md"     # Should be True
```

All should return `True` ✅

---

## 🎓 Learning Path

1. **Understand Algorithms**: Read [README.md](README.md) → Algorithm Details section
2. **Understand Implementation**: Read [algorithms.py](algorithms.py) → Study each class
3. **Understand API**: Read [app.py](app.py) → Endpoint definitions
4. **Understand Frontend**: Read [script.js](script.js) → Interaction logic
5. **Run Tests**: Execute `python test_algorithms.py`
6. **Use Application**: Follow [QUICKSTART.md](QUICKSTART.md)

---

## 🚨 Troubleshooting by File

### If `app.py` won't start:
- Check Python is installed: `python --version`
- Check Flask is installed: `pip list | grep Flask`
- Check port 5000 is free: `netstat -ano | findstr :5000`

### If frontend won't load:
- Check templates/index.html syntax
- Check static files exist (style.css, script.js)
- Open browser console (F12) for JavaScript errors

### If algorithms give wrong results:
- Run `python test_algorithms.py`
- Check test_cases.py for expected values
- Review algorithm logic in algorithms.py

### If tests fail:
- Ensure Python 3.7+ installed
- Verify algorithms.py is not corrupted
- Run individual test class if needed

---

## 📞 Quick Help

**Q: Where do I start?**
A: Run `python app.py` and visit http://localhost:5000

**Q: How do I test the algorithms?**
A: Run `python test_algorithms.py`

**Q: How do I export results?**
A: Click "Export Results (JSON)" button in web interface

**Q: How do I deploy to production?**
A: Read [DEPLOYMENT.md](DEPLOYMENT.md)

**Q: How do I modify the algorithms?**
A: Edit [algorithms.py](algorithms.py) and test with test_algorithms.py

---

**Last Updated**: March 24, 2026
**All Files**: ✅ Ready to use
