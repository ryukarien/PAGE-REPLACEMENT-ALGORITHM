# Quick Start Guide

## Installation (Windows)

Open PowerShell in the project directory and follow these steps:

### Step 1: Install Dependencies
```powershell
pip install -r requirements.txt
```

### Step 2: Run the Flask Server
```powershell
python app.py
```

You should see:
```
 * Serving Flask app 'app'
 * Debug mode: on
 * Running on http://127.0.0.1:5000
```

### Step 3: Open in Browser
Visit: **http://localhost:5000**

---

## First Test Run

Try this example:

1. **Algorithm**: Select "FIFO"
2. **Page References**: `7 0 1 2 0 3 0 4`
3. **Number of Frames**: `3`
4. **Click**: "Run Simulation"

**Expected Results**:
- Page Faults: 7
- Page Hits: 1
- Failure Rate: 87.50%
- Success Rate: 12.50%

---

## Test All Algorithms (Command Line)

To run automated tests:
```powershell
python test_algorithms.py
```

This will test all 5 algorithms with multiple test cases.

---

## Project Files

```
d:\page_replacement\
├── app.py                    # Flask server (main entry point)
├── algorithms.py             # All 5 page replacement algorithms
├── test_algorithms.py        # Test suite
├── requirements.txt          # Python dependencies
├── README.md                 # Full documentation
├── QUICKSTART.md             # This file
├── templates/
│   └── index.html            # Web interface
└── static/
    ├── style.css             # Styling (monochrome)
    └── script.js             # Frontend logic
```

---

## Troubleshooting

### Issue: "ModuleNotFoundError: No module named 'flask'"
**Solution:**
```powershell
pip install Flask Flask-CORS
```

### Issue: "Port 5000 already in use"
Check what's using port 5000:
```powershell
netstat -ano | findstr :5000
```

To use a different port, edit line in `app.py`:
```python
app.run(debug=True, host='0.0.0.0', port=8080)  # Change 5000 to 8080
```

### Issue: Browser says "Cannot connect"
- Make sure Flask is still running in PowerShell
- Try `http://127.0.0.1:5000` instead of `http://localhost:5000`
- Check Windows Firewall is not blocking Python

---

## Keyboard Shortcuts

While on the web interface:
- `Tab` - Navigate between form fields
- `Enter` - Run simulation (when form is focused)
- `Ctrl+A` - Select all text in input fields

---

## Export Your Results

After running a simulation, click **"Export Results (JSON)"** to download a file containing:
- Input parameters
- All metrics
- Step-by-step history
- Timestamp

Perfect for documentation!

---

## Running 24/7 (Production Mode)

To keep the server running without debug mode:

1. Edit `app.py` line 62:
   ```python
   app.run(debug=False, host='0.0.0.0', port=5000)
   ```

2. Run with WSGI server:
   ```powershell
   pip install gunicorn
   gunicorn -w 4 app:app
   ```

---

## Next Steps

1. ✅ Run the simulator with test cases
2. ✅ Experiment with different algorithms
3. ✅ Compare results between algorithms
4. ✅ Export results for your report
5. ✅ Take screenshots for documentation
6. ✅ Analyze the differences in algorithms

---

For full documentation, see **README.md**
