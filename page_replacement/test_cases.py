"""
Example test cases and expected outputs for Page Replacement Simulator
Use these cases to understand how each algorithm works
"""

# Test Case 1: Basic FIFO Demonstration
TEST_CASE_1 = {
    'name': 'Basic FIFO',
    'algorithm': 'FIFO',
    'pages': [7, 0, 1, 2, 0, 3, 0, 4],
    'frames': 3,
    'expected': {
        'page_faults': 7,
        'page_hits': 1,
        'failure_rate': 87.50,
        'success_rate': 12.50
    },
    'description': 'Simple example showing FIFO replacement with 8 page accesses'
}

# Test Case 2: LRU vs FIFO Comparison
TEST_CASE_2 = {
    'name': 'LRU Better Than FIFO',
    'algorithm': 'LRU',
    'pages': [7, 0, 1, 2, 0, 3, 0, 4],
    'frames': 3,
    'expected': {
        'page_faults': 6,
        'page_hits': 2,
        'failure_rate': 75.00,
        'success_rate': 25.00
    },
    'description': 'LRU produces fewer faults than FIFO for same input'
}

# Test Case 3: OPTIMAL Algorithm
TEST_CASE_3 = {
    'name': 'OPTIMAL Algorithm Performance',
    'algorithm': 'OPTIMAL',
    'pages': [7, 0, 1, 2, 0, 3, 0, 4],
    'frames': 3,
    'expected': {
        'page_faults': 5,
        'page_hits': 3,
        'failure_rate': 62.50,
        'success_rate': 37.50
    },
    'description': 'OPTIMAL achieves best performance with future knowledge'
}

# Test Case 4: Edge Case - All Pages Fit
TEST_CASE_4 = {
    'name': 'No Page Faults After Initial Load',
    'algorithm': 'FIFO',
    'pages': [1, 2, 3, 1, 2, 3, 1, 2, 3],
    'frames': 3,
    'expected': {
        'page_faults': 3,
        'page_hits': 6,
        'failure_rate': 33.33,
        'success_rate': 66.67
    },
    'description': 'Pages fit in frames after initial loading'
}

# Test Case 5: Single Frame (All Misses)
TEST_CASE_5 = {
    'name': 'Single Frame - All Different Pages',
    'algorithm': 'FIFO',
    'pages': [1, 2, 1, 3],
    'frames': 1,
    'expected': {
        'page_faults': 4,
        'page_hits': 0,
        'failure_rate': 100.00,
        'success_rate': 0.00
    },
    'description': 'Single frame cannot retain any page between accesses'
}

# Test Case 6: MRU Unusual Behavior
TEST_CASE_6 = {
    'name': 'MRU Removes Recent Page',
    'algorithm': 'MRU',
    'pages': [1, 1, 1, 2, 3, 4, 1],
    'frames': 3,
    'expected': {
        'page_faults': 4,
        'page_hits': 3,
        'failure_rate': 57.14,
        'success_rate': 42.86
    },
    'description': 'MRU removes the most recently used page (counterintuitive)'
}

# Test Case 7: Second Chance Algorithm
TEST_CASE_7 = {
    'name': 'Second Chance with Reference Bits',
    'algorithm': 'SECOND_CHANCE',
    'pages': [1, 2, 3, 4, 1, 2, 5, 1, 2],
    'frames': 3,
    'expected': {
        'page_faults': 7,
        'page_hits': 2,
        'failure_rate': 77.78,
        'success_rate': 22.22
    },
    'description': 'Second Chance gives pages a second chance before replacement'
}

# Test Case 8: Intensive Load
TEST_CASE_8 = {
    'name': 'Large Reference String',
    'algorithm': 'LRU',
    'pages': [1, 2, 3, 4, 5, 1, 2, 3, 4, 5, 1, 2, 3, 4, 5],
    'frames': 5,
    'expected': {
        'page_faults': 5,
        'page_hits': 10,
        'failure_rate': 33.33,
        'success_rate': 66.67
    },
    'description': 'Repeating pattern with fitting frame count'
}

# Algorithm Characteristics Summary
ALGORITHM_CHARACTERISTICS = {
    'FIFO': {
        'name': 'First In First Out',
        'complexity': 'O(n)',
        'pros': ['Simple implementation', 'Fast', 'Low overhead'],
        'cons': ['Poor fault rate', 'Belady\'s anomaly possible'],
        'real_world': 'Limited use - mainly educational'
    },
    'LRU': {
        'name': 'Least Recently Used',
        'complexity': 'O(n²)',
        'pros': ['Good locality', 'Practical', 'Proven effective'],
        'cons': ['Higher overhead', 'Requires tracking'],
        'real_world': 'CPU caches, virtual memory'
    },
    'MRU': {
        'name': 'Most Recently Used',
        'complexity': 'O(n²)',
        'pros': ['Fast implementation', 'Works for specific patterns'],
        'cons': ['Counterintuitive', 'Poor general performance'],
        'real_world': 'Limited specific use cases'
    },
    'OPTIMAL': {
        'name': 'Optimal (Belady\'s)',
        'complexity': 'O(n²)',
        'pros': ['Minimum fault rate', 'Best performance possible'],
        'cons': ['Requires future knowledge', 'Impractical'],
        'real_world': 'Theoretical benchmark only'
    },
    'SECOND_CHANCE': {
        'name': 'Second Chance (Clock)',
        'complexity': 'O(n)',
        'pros': ['LRU approximation', 'Practical', 'Used in real systems'],
        'cons': ['Good but not optimal'],
        'real_world': 'Linux page replacement, actual OS implementation'
    }
}

# Performance Comparison
PERFORMANCE_COMPARISON = {
    'test_suite': [TEST_CASE_1, TEST_CASE_2, TEST_CASE_3],
    'description': 'Comparing all algorithms on same input',
    'comparison': {
        'pages': [7, 0, 1, 2, 0, 3, 0, 4],
        'frames': 3,
        'results': {
            'FIFO': {'faults': 7, 'hits': 1, 'rate': 87.50},
            'LRU': {'faults': 6, 'hits': 2, 'rate': 75.00},
            'MRU': {'faults': 7, 'hits': 1, 'rate': 87.50},
            'OPTIMAL': {'faults': 5, 'hits': 3, 'rate': 62.50},
            'SECOND_CHANCE': {'faults': 6, 'hits': 2, 'rate': 75.00}
        },
        'winner': 'OPTIMAL (best fault rate)',
        'practical_winner': 'LRU/SECOND_CHANCE (good balance)'
    }
}

if __name__ == '__main__':
    print("Page Replacement Test Cases")
    print("=" * 60)
    
    test_cases = [TEST_CASE_1, TEST_CASE_2, TEST_CASE_3, TEST_CASE_4, 
                  TEST_CASE_5, TEST_CASE_6, TEST_CASE_7, TEST_CASE_8]
    
    for i, test in enumerate(test_cases, 1):
        print(f"\nTest Case {i}: {test['name']}")
        print(f"Algorithm: {test['algorithm']}")
        print(f"Pages: {test['pages']}")
        print(f"Frames: {test['frames']}")
        print(f"Expected - Faults: {test['expected']['page_faults']}, "
              f"Hits: {test['expected']['page_hits']}")
        print(f"Description: {test['description']}")
