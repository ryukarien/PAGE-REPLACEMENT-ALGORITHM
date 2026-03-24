/**
 * Page Replacement Simulator - Frontend JavaScript
 * Handles user interactions, API calls, and result visualization
 */

// DOM Elements
const algorithmSelect = document.getElementById('algorithm');
const pageReferencesInput = document.getElementById('pageReferences');
const numFramesInput = document.getElementById('numFrames');
const simulateBtn = document.getElementById('simulateBtn');
const resetBtn = document.getElementById('resetBtn');
const errorMessage = document.getElementById('errorMessage');
const resultsSection = document.getElementById('resultsSection');
const simulationTableBody = document.getElementById('simulationTableBody');
const exportBtn = document.getElementById('exportBtn');

// Metrics elements
const metricFaults = document.getElementById('metricFaults');
const metricHits = document.getElementById('metricHits');
const metricAccesses = document.getElementById('metricAccesses');
const metricFailure = document.getElementById('metricFailure');
const metricSuccess = document.getElementById('metricSuccess');
const metricAlgorithm = document.getElementById('metricAlgorithm');

// State
let lastSimulationResult = null;

/**
 * Initialize event listeners
 */
function initializeEventListeners() {
    simulateBtn.addEventListener('click', runSimulation);
    resetBtn.addEventListener('click', resetSimulation);
    exportBtn.addEventListener('click', exportResults);
}

/**
 * Show error message
 * @param {string} message - Error message to display
 */
function showError(message) {
    errorMessage.textContent = message;
    errorMessage.classList.remove('hidden');
    resultsSection.classList.add('hidden');
    
    // Auto-hide error after 5 seconds
    setTimeout(() => {
        errorMessage.classList.add('hidden');
    }, 5000);
}

/**
 * Validate input data
 * @returns {object|null} Validated data or null if invalid
 */
function validateInput() {
    const algorithm = algorithmSelect.value;
    const pageReferences = pageReferencesInput.value.trim();
    const numFrames = numFramesInput.value;
    
    // Validate algorithm selection
    if (!algorithm) {
        showError('Please select an algorithm');
        return null;
    }
    
    // Validate page references
    if (!pageReferences) {
        showError('Please enter a page reference string');
        return null;
    }
    
    // Validate that page references are valid numbers
    const pageArray = pageReferences.split(/\s+/);
    for (let page of pageArray) {
        if (isNaN(page)) {
            showError('Page references must be valid numbers separated by spaces');
            return null;
        }
    }
    
    // Validate number of frames
    if (!numFrames || numFrames <= 0) {
        showError('Number of frames must be greater than 0');
        return null;
    }
    
    if (pageArray.length === 0) {
        showError('Please enter at least one page reference');
        return null;
    }
    
    return {
        algorithm,
        page_references: pageReferences,
        num_frames: parseInt(numFrames)
    };
}

/**
 * Run the simulation
 */
async function runSimulation() {
    errorMessage.classList.add('hidden');
    
    const data = validateInput();
    if (!data) return;
    
    // Disable button during request
    simulateBtn.disabled = true;
    simulateBtn.textContent = 'Running...';
    
    try {
        const response = await fetch('/api/simulate', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify(data)
        });
        
        if (!response.ok) {
            const errorData = await response.json();
            throw new Error(errorData.error || 'Simulation failed');
        }
        
        const result = await response.json();
        lastSimulationResult = result;
        
        displayResults(result);
        resultsSection.classList.remove('hidden');
        
        // Scroll to results
        resultsSection.scrollIntoView({ behavior: 'smooth' });
    } catch (error) {
        showError(error.message || 'An error occurred during simulation');
    } finally {
        simulateBtn.disabled = false;
        simulateBtn.textContent = 'Run Simulation';
    }
}

/**
 * Display simulation results
 * @param {object} result - Simulation result object
 */
function displayResults(result) {
    const { metrics, history, algorithm } = result;
    
    // Update metrics
    metricFaults.textContent = metrics.page_faults;
    metricHits.textContent = metrics.page_hits;
    metricAccesses.textContent = metrics.total_accesses;
    metricFailure.textContent = metrics.failure_rate.toFixed(2) + '%';
    metricSuccess.textContent = metrics.success_rate.toFixed(2) + '%';
    metricAlgorithm.textContent = algorithm;
    
    // Clear and populate table
    simulationTableBody.innerHTML = '';
    
    history.forEach((step) => {
        const row = document.createElement('tr');
        
        // Format frame contents
        const frameContents = step.frames.length > 0 
            ? step.frames.join(', ')
            : 'Empty';
        
        // Determine status class
        const statusClass = step.status === 'HIT' ? 'status-hit' : 'status-fault';
        
        row.innerHTML = `
            <td>${step.step}</td>
            <td>${step.page}</td>
            <td><span class="${statusClass}">${step.status}</span></td>
            <td><code>${frameContents}</code></td>
            <td>${step.page_faults}</td>
            <td>${step.page_hits}</td>
        `;
        
        simulationTableBody.appendChild(row);
    });
}

/**
 * Reset the simulator
 */
function resetSimulation() {
    algorithmSelect.value = '';
    pageReferencesInput.value = '7 0 1 2 0 3 0 4';
    numFramesInput.value = '3';
    resultsSection.classList.add('hidden');
    errorMessage.classList.add('hidden');
    lastSimulationResult = null;
    simulationTableBody.innerHTML = '';
}

/**
 * Export results as JSON
 */
function exportResults() {
    if (!lastSimulationResult) {
        showError('No results to export. Run a simulation first.');
        return;
    }
    
    // Create export object
    const exportData = {
        timestamp: new Date().toISOString(),
        algorithm: lastSimulationResult.algorithm,
        input: {
            pages: pageReferencesInput.value,
            frames: parseInt(numFramesInput.value)
        },
        metrics: lastSimulationResult.metrics,
        history: lastSimulationResult.history
    };
    
    // Create blob and download
    const jsonString = JSON.stringify(exportData, null, 2);
    const blob = new Blob([jsonString], { type: 'application/json' });
    const url = URL.createObjectURL(blob);
    const link = document.createElement('a');
    link.href = url;
    link.download = `simulation_${lastSimulationResult.algorithm}_${Date.now()}.json`;
    document.body.appendChild(link);
    link.click();
    document.body.removeChild(link);
    URL.revokeObjectURL(url);
}

/**
 * Initialize the application
 */
document.addEventListener('DOMContentLoaded', () => {
    initializeEventListeners();
    
    // Set focus to algorithm select on load
    algorithmSelect.focus();
});
