import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import random
import time
from typing import List, Dict, Any
from backend.algorithms import (
    insertion_sort_count, binary_search_count, linear_search_count
)

def generate_test_data(size: int) -> List[Dict[str, Any]]:
    """Generate synthetic task data for benchmarking."""
    priorities = ["low", "medium", "high"]
    statuses = ["pending", "in_progress", "completed"]
    
    data = []
    for i in range(size):
        data.append({
            "id": i,
            "title": f"Task {i:04d}",
            "priority": random.choice(priorities),
            "status": random.choice(statuses),
            "due_date": None
        })
    return data

def run_benchmark():
    """Run algorithm benchmarks at different sizes."""
    print("=" * 70)
    print("TASKFLOW ALGORITHM BENCHMARK")
    print("=" * 70)
    
    sizes = [10, 500, 3000]
    
    print(f"\n{'Size':<10} {'Algorithm':<20} {'Comparisons':<15} {'Time (ms)':<15}")
    print("-" * 70)
    
    for size in sizes:
        data = generate_test_data(size)
        
        # Benchmark insertion_sort
        data_copy = [item.copy() for item in data]
        start = time.time()
        comp_count = insertion_sort_count(data_copy, "title")
        elapsed = (time.time() - start) * 1000
        print(f"{size:<10} {'Insertion Sort':<20} {comp_count:<15} {elapsed:.2f}")
        
        # Benchmark binary_search (requires sorted data)
        target = data_copy[size // 2]["title"]  # Pick middle element
        start = time.time()
        result = binary_search_count(data_copy, target, "title")
        elapsed = (time.time() - start) * 1000
        print(f"{size:<10} {'Binary Search':<20} {result['comparison_count']:<15} {elapsed:.2f}")
        
        # Benchmark linear_search
        start = time.time()
        result = linear_search_count(data, target, "title")
        elapsed = (time.time() - start) * 1000
        print(f"{size:<10} {'Linear Search':<20} {result['comparison_count']:<15} {elapsed:.2f}")
        
        print("-" * 70)
    
    print("\n" + "=" * 70)
    print("BENCHMARK COMPLETE")
    print("=" * 70)

if __name__ == "__main__":
    run_benchmark()