"""
Page Replacement Algorithms Implementation
Implements: FIFO, LRU, MRU, OPTIMAL, and SECOND CHANCE algorithms
"""

class PageReplacementSimulator:
    """Base class for page replacement algorithms"""
    
    def __init__(self, page_reference_string, num_frames):
        """
        Initialize the simulator
        
        Args:
            page_reference_string: List of page numbers
            num_frames: Number of frames in memory
        """
        self.page_reference_string = page_reference_string
        self.num_frames = num_frames
        self.frames = []
        self.page_faults = 0
        self.page_hits = 0
        self.history = []
        
    def is_page_in_frames(self, page):
        """Check if page is in frames"""
        return page in self.frames
    
    def get_metrics(self):
        """Calculate and return metrics"""
        total_accesses = len(self.page_reference_string)
        failure_rate = (self.page_faults / total_accesses * 100) if total_accesses > 0 else 0
        success_rate = (self.page_hits / total_accesses * 100) if total_accesses > 0 else 0
        
        return {
            'page_faults': self.page_faults,
            'page_hits': self.page_hits,
            'total_accesses': total_accesses,
            'failure_rate': round(failure_rate, 2),
            'success_rate': round(success_rate, 2)
        }


class FIFOSimulator(PageReplacementSimulator):
    """First In First Out (FIFO) Page Replacement Algorithm"""
    
    def __init__(self, page_reference_string, num_frames):
        super().__init__(page_reference_string, num_frames)
        self.queue = []
    
    def simulate(self):
        """Execute FIFO algorithm"""
        for i, page in enumerate(self.page_reference_string):
            page_status = "HIT" if self.is_page_in_frames(page) else "FAULT"
            
            if self.is_page_in_frames(page):
                self.page_hits += 1
            else:
                self.page_faults += 1
                
                if len(self.frames) < self.num_frames:
                    self.frames.append(page)
                    self.queue.append(page)
                else:
                    # Remove oldest page (FIFO)
                    removed_page = self.queue.pop(0)
                    self.frames.remove(removed_page)
                    self.frames.append(page)
                    self.queue.append(page)
            
            self.history.append({
                'step': i + 1,
                'page': page,
                'status': page_status,
                'frames': self.frames.copy(),
                'page_faults': self.page_faults,
                'page_hits': self.page_hits
            })
        
        return self.history


class LRUSimulator(PageReplacementSimulator):
    """Least Recently Used (LRU) Page Replacement Algorithm"""
    
    def __init__(self, page_reference_string, num_frames):
        super().__init__(page_reference_string, num_frames)
        self.access_time = {}
    
    def simulate(self):
        """Execute LRU algorithm"""
        for i, page in enumerate(self.page_reference_string):
            page_status = "HIT" if self.is_page_in_frames(page) else "FAULT"
            
            if self.is_page_in_frames(page):
                self.page_hits += 1
                self.access_time[page] = i
            else:
                self.page_faults += 1
                self.access_time[page] = i
                
                if len(self.frames) < self.num_frames:
                    self.frames.append(page)
                else:
                    # Find least recently used page
                    lru_page = min(self.frames, key=lambda p: self.access_time.get(p, -1))
                    self.frames.remove(lru_page)
                    self.frames.append(page)
            
            self.history.append({
                'step': i + 1,
                'page': page,
                'status': page_status,
                'frames': self.frames.copy(),
                'page_faults': self.page_faults,
                'page_hits': self.page_hits
            })
        
        return self.history


class MRUSimulator(PageReplacementSimulator):
    """Most Recently Used (MRU) Page Replacement Algorithm"""
    
    def __init__(self, page_reference_string, num_frames):
        super().__init__(page_reference_string, num_frames)
        self.access_order = []
    
    def simulate(self):
        """Execute MRU algorithm"""
        for i, page in enumerate(self.page_reference_string):
            page_status = "HIT" if self.is_page_in_frames(page) else "FAULT"
            
            if self.is_page_in_frames(page):
                self.page_hits += 1
                self.access_order.remove(page)
                self.access_order.append(page)
            else:
                self.page_faults += 1
                
                if len(self.frames) < self.num_frames:
                    self.frames.append(page)
                    self.access_order.append(page)
                else:
                    # Remove most recently used page
                    mru_page = self.access_order[-1]
                    self.frames.remove(mru_page)
                    self.access_order.remove(mru_page)
                    self.frames.append(page)
                    self.access_order.append(page)
            
            self.history.append({
                'step': i + 1,
                'page': page,
                'status': page_status,
                'frames': self.frames.copy(),
                'page_faults': self.page_faults,
                'page_hits': self.page_hits
            })
        
        return self.history


class OPTIMALSimulator(PageReplacementSimulator):
    """OPTIMAL Page Replacement Algorithm (Belady's Algorithm)"""
    
    def __init__(self, page_reference_string, num_frames):
        super().__init__(page_reference_string, num_frames)
    
    def get_next_use_index(self, page, current_index):
        """Get the next use index of a page"""
        try:
            return self.page_reference_string.index(page, current_index + 1)
        except ValueError:
            return float('inf')
    
    def simulate(self):
        """Execute OPTIMAL algorithm"""
        for i, page in enumerate(self.page_reference_string):
            page_status = "HIT" if self.is_page_in_frames(page) else "FAULT"
            
            if self.is_page_in_frames(page):
                self.page_hits += 1
            else:
                self.page_faults += 1
                
                if len(self.frames) < self.num_frames:
                    self.frames.append(page)
                else:
                    # Find page that will not be used for longest time
                    page_to_remove = max(
                        self.frames,
                        key=lambda p: self.get_next_use_index(p, i)
                    )
                    self.frames.remove(page_to_remove)
                    self.frames.append(page)
            
            self.history.append({
                'step': i + 1,
                'page': page,
                'status': page_status,
                'frames': self.frames.copy(),
                'page_faults': self.page_faults,
                'page_hits': self.page_hits
            })
        
        return self.history


class SecondChanceSimulator(PageReplacementSimulator):
    """Second Chance Page Replacement Algorithm"""
    
    def __init__(self, page_reference_string, num_frames):
        super().__init__(page_reference_string, num_frames)
        self.reference_bits = {}
        self.pointer = 0
    
    def simulate(self):
        """Execute Second Chance algorithm"""
        for i, page in enumerate(self.page_reference_string):
            page_status = "HIT" if self.is_page_in_frames(page) else "FAULT"
            
            if self.is_page_in_frames(page):
                self.page_hits += 1
                self.reference_bits[page] = 1
            else:
                self.page_faults += 1
                
                if len(self.frames) < self.num_frames:
                    self.frames.append(page)
                    self.reference_bits[page] = 1
                else:
                    # Find page to replace using second chance algorithm
                    while True:
                        victim = self.frames[self.pointer]
                        if self.reference_bits.get(victim, 0) == 0:
                            self.frames[self.pointer] = page
                            self.reference_bits[page] = 1
                            del self.reference_bits[victim]
                            self.pointer = (self.pointer + 1) % self.num_frames
                            break
                        else:
                            self.reference_bits[victim] = 0
                            self.pointer = (self.pointer + 1) % self.num_frames
            
            self.history.append({
                'step': i + 1,
                'page': page,
                'status': page_status,
                'frames': self.frames.copy(),
                'page_faults': self.page_faults,
                'page_hits': self.page_hits
            })
        
        return self.history


def run_simulation(algorithm_name, page_reference_string, num_frames):
    """
    Run simulation for given algorithm
    
    Args:
        algorithm_name: Name of algorithm (FIFO, LRU, MRU, OPTIMAL, SECOND_CHANCE)
        page_reference_string: List of page numbers
        num_frames: Number of frames
    
    Returns:
        Dictionary with history and metrics
    """
    algorithms = {
        'FIFO': FIFOSimulator,
        'LRU': LRUSimulator,
        'MRU': MRUSimulator,
        'OPTIMAL': OPTIMALSimulator,
        'SECOND_CHANCE': SecondChanceSimulator
    }
    
    if algorithm_name not in algorithms:
        raise ValueError(f"Unknown algorithm: {algorithm_name}")
    
    simulator = algorithms[algorithm_name](page_reference_string, num_frames)
    history = simulator.simulate()
    metrics = simulator.get_metrics()
    
    return {
        'history': history,
        'metrics': metrics,
        'algorithm': algorithm_name
    }
