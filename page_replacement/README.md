# Page Replacement Simulator

A comprehensive, interactive simulator for demonstrating and comparing multiple page replacement algorithms used in Operating Systems memory management.

## Project Overview

This project implements a full-stack application with:
- **Backend**: Python implementation of 5 page replacement algorithms
- **Frontend**: Interactive web interface with real-time visualization
- **Server**: Flask REST API for algorithm execution

## Features

### Supported Algorithms
1. **FIFO (First In First Out)** - Replaces the oldest page in memory
2. **LRU (Least Recently Used)** - Replaces the page with the least recent access time
3. **MRU (Most Recently Used)** - Replaces the most recently accessed page
4. **OPTIMAL (Belady's Algorithm)** - Replaces the page that will be used furthest in the future
5. **Second Chance** - Gives pages a second chance before replacement using reference bits

### Metrics Provided
- **Page Faults**: Number of times a requested page is not in memory
- **Page Hits**: Number of successful page accesses in memory
- **Failure Rate**: Percentage of page faults (failures)
- **Success Rate**: Percentage of page hits (successes)
- **Step-by-Step Visualization**: Frame allocation at each step

## Project Structure

```
page_replacement/
├── algorithms.py              # Core algorithm implementations
├── app.py                     # Flask backend server
├── requirements.txt           # Python dependencies
├── templates/
│   └── index.html            # Main web interface
├── static/
│   ├── style.css             # Monochrome UI styling
│   └── script.js             # Frontend interactivity
└── README.md                 # This file
```

## System Requirements

### Software
- Python 3.7+
- Flask 2.3+
- Modern web browser (Chrome, Edge, Firefox, Safari)
- Windows, macOS, or Linux

### Hardware
- Minimum 2GB RAM
- 100MB free disk space

## Installation & Setup

### 1. Install Python Dependencies

```bash
# Navigate to project directory
cd page_replacement

# Install required packages
pip install -r requirements.txt
```

### 2. Run the Application

```bash
# Start Flask development server
python app.py
```

The server will start on `http://localhost:5000`

### 3. Access the Web Interface

Open your web browser and navigate to:
```
http://localhost:5000
```

## Usage Guide

### Step 1: Select an Algorithm
Choose from the dropdown menu:
- FIFO
- LRU
- MRU
- OPTIMAL
- Second Chance

### Step 2: Enter Input Data

**Page Reference String**
- Enter space-separated page numbers (e.g., `7 0 1 2 0 3 0 4`)
- Pages must be non-negative integers

**Number of Frames**
- Enter the number of physical memory frames (1-10)
- This is the size of the page replacement buffer

### Step 3: Run Simulation

Click the "Run Simulation" button to execute the algorithm.

### Step 4: Analyze Results

The results display includes:

**Metrics Panel** (Top)
- Total Page Faults
- Total Page Hits
- Total Accesses
- Failure Rate (%)
- Success Rate (%)
- Algorithm name

**Step-by-Step Table** (Bottom)
- Step number
- Requested page
- Result (HIT or FAULT)
- Current frame contents
- Cumulative fault count
- Cumulative hit count

### Step 5: Export Results (Optional)

Click "Export Results (JSON)" to download simulation data in JSON format for documentation or analysis.

## Example Test Cases

### Test Case 1: Basic FIFO
```
Algorithm: FIFO
Pages: 7 0 1 2 0 3 0 4
Frames: 3
Expected Faults: 6
```

### Test Case 2: LRU with Repeating Access
```
Algorithm: LRU
Pages: 1 2 3 4 1 2 5 1 2 3 4 5
Frames: 4
Expected Faults: 8
```

### Test Case 3: OPTIMAL Comparison
```
Algorithm: OPTIMAL
Pages: 7 0 1 2 0 3 0 4 2 3 2 3
Frames: 3
Expected Faults: 6 (Fewer than FIFO)
```

## Algorithm Details

### FIFO (First In First Out)
- **Principle**: Replaces the oldest page in memory
- **Complexity**: O(1)
- **Characteristics**: Simple but can have poor performance (Belady's anomaly)
- **Use Case**: Basic replacement, minimal overhead

### LRU (Least Recently Used)
- **Principle**: Replaces the page not used for the longest time
- **Complexity**: O(n) for finding LRU page
- **Characteristics**: Good locality of reference
- **Use Case**: Cache systems, practical applications

### MRU (Most Recently Used)
- **Principle**: Replaces the most recently used page
- **Complexity**: O(n)
- **Characteristics**: Works well for certain patterns but counterintuitive
- **Use Case**: Specific memory access patterns

### OPTIMAL (Belady's Algorithm)
- **Principle**: Replaces the page used furthest in the future
- **Complexity**: O(n²) - requires knowledge of future page accesses
- **Characteristics**: Theoretical minimum faults but impractical
- **Use Case**: Performance upper bound for comparison

### Second Chance
- **Principle**: Gives pages a second chance using reference bits
- **Complexity**: O(n)
- **Characteristics**: Practical approximation of LRU
- **Use Case**: Real operating systems (clock algorithm)

## API Documentation

### POST /api/simulate

**Request Body:**
```json
{
  "algorithm": "FIFO",
  "page_references": "7 0 1 2 0 3 0 4",
  "num_frames": 3
}
```

**Response (Success 200):**
```json
{
  "success": true,
  "algorithm": "FIFO",
  "metrics": {
    "page_faults": 6,
    "page_hits": 2,
    "total_accesses": 8,
    "failure_rate": 75.0,
    "success_rate": 25.0
  },
  "history": [
    {
      "step": 1,
      "page": 7,
      "status": "FAULT",
      "frames": [7],
      "page_faults": 1,
      "page_hits": 0
    },
    ...
  ]
}
```

**Error Response (400):**
```json
{
  "error": "Invalid page reference string"
}
```

### GET /api/algorithms

Returns list of available algorithms.

**Response:**
```json
{
  "algorithms": ["FIFO", "LRU", "MRU", "OPTIMAL", "SECOND_CHANCE"]
}
```

## Code Quality & Structure

### Backend (algorithms.py)
- **Object-Oriented Design**: Base class with algorithm-specific implementations
- **Clear Methods**: Separate concern between initialization and simulation
- **Metrics Calculation**: Automatic computation of performance metrics
- **Well-Documented**: Docstrings for all classes and methods

### Frontend (JavaScript)
- **Event-Driven**: Responsive to user interactions
- **Error Handling**: User-friendly error messages
- **Data Validation**: Input validation before API calls
- **Dynamic Rendering**: Results updated without page reload

### UI/UX (HTML/CSS)
- **Monochrome Design**: Professional, clean aesthetic
- **Responsive Layout**: Works on desktop and mobile devices
- **Accessibility**: Semantic HTML, clear typography
- **Performance**: Minimal CSS animations, efficient rendering

## Testing

### Manual Testing
Run the following test cases to verify implementation:

```bash
# Test 1: FIFO with simple sequence
Algorithm: FIFO, Pages: 1 2 3 1 2 4, Frames: 3
Expected: 4 faults, 2 hits

# Test 2: LRU with repeated access
Algorithm: LRU, Pages: 1 2 3 4 1 2 5, Frames: 3
Expected: 5 faults, 2 hits

# Test 3: Edge case with single frame
Algorithm: FIFO, Pages: 1 2 1 3, Frames: 1
Expected: 4 faults (all are faults)
```

## Computational Complexity

| Algorithm | Time | Space | Practical |
|-----------|------|-------|-----------|
| FIFO | O(n) | O(k) | Yes |
| LRU | O(n²) | O(k) | Yes |
| MRU | O(n²) | O(k) | Limited |
| OPTIMAL | O(n²) | O(k) | No |
| Second Chance | O(n²) | O(k) | Yes |

*n = page reference length, k = number of frames*

## Performance Considerations

- **FIFO**: Fastest algorithm, but may have poor fault rates
- **LRU**: Balanced performance and fault rates
- **OPTIMAL**: Best fault rate but requires future knowledge
- **Second Chance**: Good approximation of LRU with lower overhead

## Troubleshooting

### Issue: Port 5000 Already in Use
```bash
# Change port in app.py, line: app.run(port=YOUR_PORT)
# Or kill process using port 5000
# Windows: netstat -ano | findstr :5000
# Linux/Mac: lsof -i :5000
```

### Issue: Module Not Found (Flask, CORS)
```bash
# Ensure you're in correct directory and install dependencies
pip install -r requirements.txt
```

### Issue: Cannot Connect to localhost:5000
- Ensure Flask server is running
- Check firewall settings
- Try accessing http://127.0.0.1:5000 instead

## Browser Compatibility

- ✅ Chrome/Chromium 90+
- ✅ Firefox 88+
- ✅ Microsoft Edge 90+
- ✅ Safari 14+

## Learning Outcomes

After completing this project, you will understand:
1. How page replacement algorithms work
2. The trade-offs between different algorithms
3. Memory management in operating systems
4. Performance metrics and their calculation
5. Full-stack web application development

## References & Citations

### Algorithm References
- Silberschatz, A., Galvin, P. B., & Gagne, G. (2018). Operating System Concepts (10th ed.)
- Tanenbaum, A. S. (2014). Modern Operating Systems (4th ed.)

### Technology Documentation
- Flask Documentation: https://flask.palletsprojects.com/
- MDN Web Docs: https://developer.mozilla.org/
- Python Official Documentation: https://docs.python.org/3/

## Project Completion Checklist

- [x] FIFO Algorithm Implementation
- [x] LRU Algorithm Implementation
- [x] MRU Algorithm Implementation
- [x] OPTIMAL Algorithm Implementation
- [x] Second Chance Algorithm Implementation
- [x] Flask Backend Server
- [x] HTML/CSS Web Interface
- [x] JavaScript Frontend Interactivity
- [x] Metrics Calculation (Faults, Hits, Rates)
- [x] Step-by-Step Visualization
- [x] Input Validation
- [x] Error Handling
- [x] Export Functionality
- [x] Responsive Design
- [x] Documentation

## Future Enhancements

- Add graph visualization of fault/hit trends
- Implement real-time step-through animation
- Add custom algorithm input
- Generate comparison reports between algorithms
- Add database for storing history
- Implement unit tests
- Add performance benchmarking

## License

This project is provided for educational purposes.

## Author

Page Replacement Simulator - Operating Systems Project 2026

---

**Last Updated**: March 2026
