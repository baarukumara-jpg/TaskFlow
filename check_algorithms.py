import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from backend.algorithms import (
    insertion_sort, binary_search, linear_search,
    insertion_sort_count, binary_search_count, linear_search_count
)

def run_checks():
    """Run algorithm verification checks."""
    print("=" * 60)
    print("TASKFLOW ALGORITHM VERIFICATION CHECKS")
    print("=" * 60)
    
    # Test 1: insertion_sort on empty list
    print("\n1. Testing insertion_sort on empty list...")
    try:
        empty_list = []
        insertion_sort(empty_list, "title")
        if empty_list == []:
            print("PASS: insertion_sort on empty list leaves it empty")
        else:
            print(f"FAIL: Expected [], got {empty_list}")
    except Exception as e:
        print(f"FAIL: Exception occurred - {e}")
    
    # Test 2: insertion_sort on single-element list
    print("\n2. Testing insertion_sort on single-element list...")
    try:
        single = [{"title": "Test", "priority": "high"}]
        insertion_sort(single, "title")
        if single == [{"title": "Test", "priority": "high"}]:
            print("PASS: insertion_sort on single-element list leaves it unchanged")
        else:
            print(f"FAIL: Expected [{{'title': 'Test'}}], got {single}")
    except Exception as e:
        print(f"FAIL: Exception occurred - {e}")
    
    # Test 3: binary_search finds value at first index
    print("\n3. Testing binary_search - first index...")
    try:
        sorted_list = [
            {"title": "apple", "id": 1},
            {"title": "banana", "id": 2},
            {"title": "cherry", "id": 3}
        ]
        result = binary_search(sorted_list, "apple", "title")
        if result == 0:
            print("PASS: binary_search correctly finds value at first index")
        else:
            print(f"FAIL: Expected 0, got {result}")
    except Exception as e:
        print(f"FAIL: Exception occurred - {e}")
    
    # Test 4: binary_search finds value at middle index
    print("\n4. Testing binary_search - middle index...")
    try:
        sorted_list = [
            {"title": "apple", "id": 1},
            {"title": "banana", "id": 2},
            {"title": "cherry", "id": 3}
        ]
        result = binary_search(sorted_list, "banana", "title")
        if result == 1:
            print("PASS: binary_search correctly finds value at middle index")
        else:
            print(f"FAIL: Expected 1, got {result}")
    except Exception as e:
        print(f"FAIL: Exception occurred - {e}")
    
    # Test 5: binary_search finds value at last index
    print("\n5. Testing binary_search - last index...")
    try:
        sorted_list = [
            {"title": "apple", "id": 1},
            {"title": "banana", "id": 2},
            {"title": "cherry", "id": 3}
        ]
        result = binary_search(sorted_list, "cherry", "title")
        if result == 2:
            print("PASS: binary_search correctly finds value at last index")
        else:
            print(f"FAIL: Expected 2, got {result}")
    except Exception as e:
        print(f"FAIL: Exception occurred - {e}")
    
    # Test 6: binary_search returns -1 for absent value
    print("\n6. Testing binary_search - absent value...")
    try:
        sorted_list = [
            {"title": "apple", "id": 1},
            {"title": "banana", "id": 2},
            {"title": "cherry", "id": 3}
        ]
        result = binary_search(sorted_list, "grape", "title")
        if result == -1:
            print("PASS: binary_search correctly returns -1 for absent value")
        else:
            print(f"FAIL: Expected -1, got {result}")
    except Exception as e:
        print(f"FAIL: Exception occurred - {e}")
    
    # Test 7: insertion_sort_count returns int and sorts correctly
    print("\n7. Testing insertion_sort_count...")
    try:
        test_list = [
            {"title": "banana", "priority": "medium"},
            {"title": "apple", "priority": "high"},
            {"title": "cherry", "priority": "low"}
        ]
        original_order = [item["title"] for item in test_list]
        
        # Get copy to test sorting
        test_copy = [item.copy() for item in test_list]
        count = insertion_sort_count(test_copy, "title")
        
        # Check if sorted
        sorted_titles = [item["title"] for item in test_copy]
        expected_sorted = ["apple", "banana", "cherry"]
        
        if sorted_titles == expected_sorted and isinstance(count, int):
            print("PASS: insertion_sort_count sorts correctly and returns int")
        else:
            print(f"FAIL: Sorted: {sorted_titles}, Expected: {expected_sorted}, Count: {count}")
    except Exception as e:
        print(f"FAIL: Exception occurred - {e}")
    
    # Test 8: binary_search_count returns index and comparison count
    print("\n8. Testing binary_search_count...")
    try:
        sorted_list = [
            {"title": "apple", "id": 1},
            {"title": "banana", "id": 2},
            {"title": "cherry", "id": 3}
        ]
        result = binary_search_count(sorted_list, "banana", "title")
        if result["index"] == 1 and isinstance(result["comparison_count"], int) and result["comparison_count"] > 0:
            print("PASS: binary_search_count returns correct index and comparison count")
        else:
            print(f"FAIL: Expected index 1, got {result}")
    except Exception as e:
        print(f"FAIL: Exception occurred - {e}")
    
    # Test 9: linear_search_count returns index and comparison count
    print("\n9. Testing linear_search_count...")
    try:
        test_list = [
            {"title": "apple", "id": 1},
            {"title": "banana", "id": 2},
            {"title": "cherry", "id": 3}
        ]
        # Test for present value
        result = linear_search_count(test_list, "banana", "title")
        if result["index"] == 1 and isinstance(result["comparison_count"], int) and result["comparison_count"] > 0:
            print("PASS: linear_search_count returns correct index and comparison count")
        else:
            print(f"FAIL: Expected index 1, got {result}")
    except Exception as e:
        print(f"FAIL: Exception occurred - {e}")
    
    print("\n" + "=" * 60)
    print("VERIFICATION COMPLETE")
    print("=" * 60)

if __name__ == "__main__":
    run_checks()