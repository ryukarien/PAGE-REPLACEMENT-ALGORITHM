"""
Flask Backend Server for Page Replacement Simulator
Handles API requests and returns simulation results
"""

from flask import Flask, render_template, request, jsonify
from flask_cors import CORS
from algorithms import run_simulation
import json

app = Flask(__name__)
CORS(app)

@app.route('/')
def index():
    """Serve the main HTML page"""
    return render_template('index.html')

@app.route('/api/simulate', methods=['POST'])
def simulate():
    """
    API endpoint for running simulations
    
    Expected JSON payload:
    {
        "algorithm": "FIFO",
        "page_references": "7 0 1 2 0 3 0 4",
        "num_frames": 3
    }
    """
    try:
        data = request.get_json()
        
        # Validate input
        if not data:
            return jsonify({'error': 'No data provided'}), 400
        
        algorithm = data.get('algorithm', '').upper()
        page_references = data.get('page_references', '')
        num_frames = data.get('num_frames')
        
        # Parse page references
        try:
            page_list = [int(x) for x in page_references.split()]
        except ValueError:
            return jsonify({'error': 'Invalid page reference string'}), 400
        
        # Validate frame count
        try:
            num_frames = int(num_frames)
            if num_frames <= 0:
                return jsonify({'error': 'Number of frames must be positive'}), 400
        except (ValueError, TypeError):
            return jsonify({'error': 'Invalid number of frames'}), 400
        
        # Run simulation
        result = run_simulation(algorithm, page_list, num_frames)
        
        return jsonify({
            'success': True,
            'algorithm': result['algorithm'],
            'history': result['history'],
            'metrics': result['metrics']
        }), 200
    
    except ValueError as e:
        return jsonify({'error': str(e)}), 400
    except Exception as e:
        return jsonify({'error': f'Server error: {str(e)}'}), 500

@app.route('/api/algorithms', methods=['GET'])
def get_algorithms():
    """Return list of available algorithms"""
    return jsonify({
        'algorithms': [
            'FIFO',
            'LRU',
            'MRU',
            'OPTIMAL',
            'SECOND_CHANCE'
        ]
    }), 200

@app.errorhandler(404)
def not_found(error):
    """Handle 404 errors"""
    return jsonify({'error': 'Endpoint not found'}), 404

@app.errorhandler(500)
def server_error(error):
    """Handle 500 errors"""
    return jsonify({'error': 'Internal server error'}), 500

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
