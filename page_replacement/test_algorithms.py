"""
Test Suite for Page Replacement Algorithms
Run this file to verify algorithm implementations
"""

from algorithms import run_simulation

def print_test_header(title):
    """Print a formatted test header"""
    print("\n" + "="*80)
    print(f"  {title}")
    print("="*80)

def print_results(result):
    """Print formatted simulation results"""
    metrics = result['metrics']
    print(f"\nAlgorithm: {result['algorithm']}")
    print(f"Page Faults: {metrics['page_faults']}")
    print(f"Page Hits: {metrics['page_hits']}")
    print(f"Total Accesses: {metrics['total_accesses']}")
    print(f"Failure Rate: {metrics['failure_rate']:.2f}%")
    print(f"Success Rate: {metrics['success_rate']:.2f}%")
    
    # Show first 5 and last 3 steps
    print(f"\nFirst 5 Steps:")
    print(f"{'Step':<6} {'Page':<6} {'Status':<8} {'Frames':<25} {'Faults':<8} {'Hits':<8}")
    print("-" * 65)
    
    for step in result['history'][:5]:
        frames_str = str(step['frames'])[:20]
        print(f"{step['step']:<6} {step['page']:<6} {step['status']:<8} {frames_str:<25} {step['page_faults']:<8} {step['page_hits']:<8}")
    
    if len(result['history']) > 8:
        print("...")
    
    print(f"\nLast 3 Steps:")
    for step in result['history'][-3:]:
        frames_str = str(step['frames'])[:20]
        print(f"{step['step']:<6} {step['page']:<6} {step['status']:<8} {frames_str:<25} {step['page_faults']:<8} {step['page_hits']:<8}")

def test_fifo():
    """Test FIFO Algorithm"""
    print_test_header("TEST 1: FIFO Algorithm")
    
    # Test case 1
    page_refs = [7, 0, 1, 2, 0, 3, 0, 4]
    frames = 3
    result = run_simulation('FIFO', page_refs, frames)
    print(f"\nTest Case 1: Basic FIFO")
    print(f"Pages: {' '.join(map(str, page_refs))}")
    print(f"Frames: {frames}")
    print_results(result)
    
    # Test case 2
    print(f"\n{'-'*80}")
    page_refs = [1, 2, 3, 4, 1, 2, 5, 1, 2, 3, 4, 5]
    frames = 3
    result = run_simulation('FIFO', page_refs, frames)
    print(f"\nTest Case 2: FIFO with More Pages")
    print(f"Pages: {' '.join(map(str, page_refs))}")
    print(f"Frames: {frames}")
    print_results(result)

def test_lru():
    """Test LRU Algorithm"""
    print_test_header("TEST 2: LRU Algorithm")
    
    # Test case 1
    page_refs = [7, 0, 1, 2, 0, 3, 0, 4]
    frames = 3
    result = run_simulation('LRU', page_refs, frames)
    print(f"\nTest Case 1: Basic LRU")
    print(f"Pages: {' '.join(map(str, page_refs))}")
    print(f"Frames: {frames}")
    print_results(result)
    
    # Test case 2
    print(f"\n{'-'*80}")
    page_refs = [1, 2, 3, 4, 1, 2, 5, 1, 2, 3, 4, 5]
    frames = 4
    result = run_simulation('LRU', page_refs, frames)
    print(f"\nTest Case 2: LRU with 4 Frames")
    print(f"Pages: {' '.join(map(str, page_refs))}")
    print(f"Frames: {frames}")
    print_results(result)

def test_mru():
    """Test MRU Algorithm"""
    print_test_header("TEST 3: MRU Algorithm")
    
    # Test case 1
    page_refs = [7, 0, 1, 2, 0, 3, 0, 4]
    frames = 3
    result = run_simulation('MRU', page_refs, frames)
    print(f"\nTest Case 1: Basic MRU")
    print(f"Pages: {' '.join(map(str, page_refs))}")
    print(f"Frames: {frames}")
    print_results(result)
    
    # Test case 2
    print(f"\n{'-'*80}")
    page_refs = [1, 1, 1, 2, 3, 4, 1, 2]
    frames = 3
    result = run_simulation('MRU', page_refs, frames)
    print(f"\nTest Case 2: MRU with Repeated Access")
    print(f"Pages: {' '.join(map(str, page_refs))}")
    print(f"Frames: {frames}")
    print_results(result)

def test_optimal():
    """Test OPTIMAL Algorithm"""
    print_test_header("TEST 4: OPTIMAL Algorithm")
    
    # Test case 1
    page_refs = [7, 0, 1, 2, 0, 3, 0, 4]
    frames = 3
    result = run_simulation('OPTIMAL', page_refs, frames)
    print(f"\nTest Case 1: Basic OPTIMAL")
    print(f"Pages: {' '.join(map(str, page_refs))}")
    print(f"Frames: {frames}")
    print_results(result)
    
    # Test case 2
    print(f"\n{'-'*80}")
    page_refs = [4, 7, 6, 5, 7, 6, 4, 7, 6, 5, 7, 6]
    frames = 3
    result = run_simulation('OPTIMAL', page_refs, frames)
    print(f"\nTest Case 2: OPTIMAL Demonstrating Optimal Replacement")
    print(f"Pages: {' '.join(map(str, page_refs))}")
    print(f"Frames: {frames}")
    print_results(result)

def test_second_chance():
    """Test Second Chance Algorithm"""
    print_test_header("TEST 5: Second Chance Algorithm")
    
    # Test case 1
    page_refs = [7, 0, 1, 2, 0, 3, 0, 4]
    frames = 3
    result = run_simulation('SECOND_CHANCE', page_refs, frames)
    print(f"\nTest Case 1: Basic Second Chance")
    print(f"Pages: {' '.join(map(str, page_refs))}")
    print(f"Frames: {frames}")
    print_results(result)
    
    # Test case 2
    print(f"\n{'-'*80}")
    page_refs = [1, 2, 3, 4, 1, 2, 5, 1, 2, 3, 4, 5]
    frames = 3
    result = run_simulation('SECOND_CHANCE', page_refs, frames)
    print(f"\nTest Case 2: Second Chance with Circular Queue")
    print(f"Pages: {' '.join(map(str, page_refs))}")
    print(f"Frames: {frames}")
    print_results(result)

def test_comparison():
    """Compare all algorithms with same input"""
    print_test_header("COMPARISON: All Algorithms Side-by-Side")
    
    page_refs = [7, 0, 1, 2, 0, 3, 0, 4]
    frames = 3
    algorithms = ['FIFO', 'LRU', 'MRU', 'OPTIMAL', 'SECOND_CHANCE']
    
    print(f"\nCommon Test Data:")
    print(f"Pages: {' '.join(map(str, page_refs))}")
    print(f"Frames: {frames}")
    print(f"\n{'Algorithm':<15} {'Faults':<10} {'Hits':<10} {'Failure %':<12} {'Success %':<12}")
    print("-" * 59)
    
    for algo in algorithms:
        result = run_simulation(algo, page_refs, frames)
        metrics = result['metrics']
        print(f"{algo:<15} {metrics['page_faults']:<10} {metrics['page_hits']:<10} {metrics['failure_rate']:<12.2f} {metrics['success_rate']:<12.2f}")

def test_edge_cases():
    """Test edge cases"""
    print_test_header("EDGE CASES")
    
    # Single frame
    print(f"\nEdge Case 1: Single Frame")
    page_refs = [1, 2, 1, 3]
    frames = 1
    result = run_simulation('FIFO', page_refs, frames)
    print(f"Pages: {' '.join(map(str, page_refs))}, Frames: {frames}")
    print(f"Result: {result['metrics']['page_faults']} faults, {result['metrics']['page_hits']} hits")
    print(f"Expected: 4 faults, 0 hits (all different pages, frames overflow)")
    
    # No page faults
    print(f"\nEdge Case 2: All Pages Fit in Frames (No Faults)")
    page_refs = [1, 2, 3, 1, 2, 3]
    frames = 3
    result = run_simulation('FIFO', page_refs, frames)
    print(f"Pages: {' '.join(map(str, page_refs))}, Frames: {frames}")
    print(f"Result: {result['metrics']['page_faults']} faults, {result['metrics']['page_hits']} hits")
    print(f"Expected: 3 faults (initial), 3 hits (re-accesses)")
    
    # Single page repeated
    print(f"\nEdge Case 3: Single Page Repeated")
    page_refs = [5, 5, 5, 5, 5]
    frames = 2
    result = run_simulation('LRU', page_refs, frames)
    print(f"Pages: {' '.join(map(str, page_refs))}, Frames: {frames}")
    print(f"Result: {result['metrics']['page_faults']} faults, {result['metrics']['page_hits']} hits")
    print(f"Expected: 1 fault, 4 hits")

def main():
    """Run all tests"""
    print("\n" + "="*80)
    print("  PAGE REPLACEMENT ALGORITHMS - TEST SUITE")
    print("="*80)
    
    try:
        test_fifo()
        test_lru()
        test_mru()
        test_optimal()
        test_second_chance()
        test_comparison()
        test_edge_cases()
        
        print("\n" + "="*80)
        print("  ALL TESTS COMPLETED SUCCESSFULLY")
        print("="*80 + "\n")
        
    except Exception as e:
        print(f"\n\nERROR during testing: {str(e)}")
        print("Please check algorithm implementations.\n")
        import traceback
        traceback.print_exc()

if __name__ == '__main__':
    main()
