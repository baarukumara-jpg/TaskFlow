from typing import List, Dict, Any, Union

def insertion_sort(records: List[Dict[str, Any]], key: str) -> None:
    """
    Sorts a list of dictionaries in place using insertion sort.
    Mutates the original list.
    """
    if not records or len(records) <= 1:
        return
    
    for i in range(1, len(records)):
        key_value = records[i][key]
        j = i - 1
        
        while j >= 0 and records[j][key] > key_value:
            records[j + 1] = records[j]
            j -= 1
        
        records[j + 1] = records[i]

def binary_search(sorted_records: List[Dict[str, Any]], target_value: Any, key: str) -> int:
    """
    Performs binary search on a list sorted by key.
    Returns the index of the target or -1 if not found.
    """
    low = 0
    high = len(sorted_records) - 1
    
    while low <= high:
        mid = (low + high) // 2
        mid_value = sorted_records[mid][key]
        
        if mid_value == target_value:
            return mid
        elif mid_value < target_value:
            low = mid + 1
        else:
            high = mid - 1
    
    return -1

def linear_search(records: List[Dict[str, Any]], target_value: Any, key: str) -> int:
    """
    Performs linear search on a list.
    Returns the index of the first match or -1 if not found.
    """
    for i, record in enumerate(records):
        if record[key] == target_value:
            return i
    return -1

# Counting wrappers for benchmarking
def insertion_sort_count(records: List[Dict[str, Any]], key: str) -> int:
    """
    Sorts a list of dictionaries in place using insertion sort.
    Returns the number of comparisons performed.
    """
    if not records or len(records) <= 1:
        return 0
    
    comparisons = 0
    
    for i in range(1, len(records)):
        key_value = records[i][key]
        j = i - 1
        
        while j >= 0:
            comparisons += 1
            if records[j][key] > key_value:
                records[j + 1] = records[j]
                j -= 1
            else:
                break
        
        records[j + 1] = records[i]
    
    return comparisons

def binary_search_count(sorted_records: List[Dict[str, Any]], target_value: Any, key: str) -> Dict[str, Any]:
    """
    Performs binary search and returns both index and comparison count.
    """
    low = 0
    high = len(sorted_records) - 1
    comparisons = 0
    
    while low <= high:
        mid = (low + high) // 2
        comparisons += 1
        mid_value = sorted_records[mid][key]
        
        if mid_value == target_value:
            return {"index": mid, "comparison_count": comparisons}
        elif mid_value < target_value:
            low = mid + 1
        else:
            high = mid - 1
    
    return {"index": -1, "comparison_count": comparisons}

def linear_search_count(records: List[Dict[str, Any]], target_value: Any, key: str) -> Dict[str, Any]:
    """
    Performs linear search and returns both index and comparison count.
    """
    comparisons = 0
    
    for i, record in enumerate(records):
        comparisons += 1
        if record[key] == target_value:
            return {"index": i, "comparison_count": comparisons}
    
    return {"index": -1, "comparison_count": comparisons}