"""
===========================================================
UNIT 7 DISCUSSION: SORTING ALGORITHMS (BUBBLE SORT VS MERGE SORT)
===========================================================

STUDENT INSTRUCTIONS:

This project explores two fundamental sorting algorithms:
- Bubble Sort (iterative, comparison-based)
- Merge Sort (recursive, divide-and-conquer)

Your goal is to demonstrate both your coding ability and your
understanding of algorithm efficiency and behavior.
"""


def bubble_sort(lst):
    """
    TODO (Student):
    Implement Bubble Sort.

    Requirements:
    - Create a copy of the original list.
    - Compare adjacent elements.
    - Swap elements when they are out of order.
    - Continue until the list is sorted.
    - Return the sorted list.
    - Add meaningful comments.

    """
    lstCopy = lst.copy()  # Create a copy of the original list to avoid modifying it
    n = len(lstCopy)  # Get the length of the list
    swap = False  # Initialize a flag to track if any swaps were made
    for i in range(n):  # Iterate through the list n times
        swap = False  # Reset the swap flag for each iteration
        for j in range(0, n - i - 1):  # Last i elements are already sorted
            if lstCopy[j] > lstCopy[j + 1]:  # Compare adjacent elements
                # Swap if they are in the wrong order
                lstCopy[j], lstCopy[j + 1] = lstCopy[j + 1], lstCopy[j]
                swap = True  # Set the swap flag to True
        if not swap:  # If no swaps were made, the list is sorted
            break
    return lstCopy  # Return the sorted list


def merge_sort(lst):
    """
    TODO (Student):
    Implement Merge Sort.

    Requirements:
    - Use recursion.
    - Divide the list into smaller halves.
    - Sort each half recursively.
    - Merge the sorted halves together.
    - Return the sorted list.
    - Add meaningful comments.

    """
    if len(lst) <= 1:
        return lst # Base case: a list of length 0 or 1 is already sorted
    mid = len(lst) // 2 # Find the midpoint of the list
    left = merge_sort(lst[:mid]) # Recursively sort the left half
    right = merge_sort(lst[mid:]) # Recursively sort the right half
    return merge(left, right)


def merge(left, right):
    """
    TODO (Student):
    Implement the merge step used by Merge Sort.

    Requirements:
    - Compare values from the left and right lists.
    - Build a new sorted result list.
    - Append any remaining values.
    - Return the merged sorted list.
    - Add meaningful comments.
    """
    result = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    # Append any remaining elements from left or right
    result.extend(left[i:])
    result.extend(right[j:])
    return result

def main():
    print("=== UNIT 7: SORTING ALGORITHMS ===")

    # ===============================
    # TODO (Student): DATASET #1
    # ===============================
    #
    # Requirements:
    # 1. Create an unsorted list containing at least 7 values.
    # 2. Display the original list.
    # 3. Sort the list using Bubble Sort.
    # 4. Sort the same list using Merge Sort.
    # 5. Clearly label and display all results.

    print("\n=== DATASET #1 ===")
    dataset1 = [64, 34, 25, 12, 22, 11, 90, 81]
    print(f"Original list: {dataset1}")
    print(f"Bubble Sort: {bubble_sort(dataset1)}")
    print(f"Merge Sort: {merge_sort(dataset1)}")
    print(f"Results match: {bubble_sort(dataset1) == merge_sort(dataset1)}")

    # ===============================
    # TODO (Student): DATASET #2
    # ===============================
    #
    # Requirements:
    # 1. Create a second dataset.
    # 2. Use different values than Dataset #1.
    # 3. Sort using both algorithms.
    # 4. Compare the results.

    print("\n=== DATASET #2 ===")
    print("TODO: Create a second dataset and compare sorting results.")
    dataset2 = [5, 2, 8, 1, 9, 3]
    print(f"Original list: {dataset2}")
    print(f"Bubble Sort: {bubble_sort(dataset2)}")
    print(f"Merge Sort: {merge_sort(dataset2)}")
    print(f"Results match: {bubble_sort(dataset2) == merge_sort(dataset2)}")

    # ===============================
    # TODO (Student): EDGE CASES
    # ===============================
    #
    # Demonstrate at least two edge cases.
    #
    # Example ideas:
    # - Empty list
    # - Already sorted list
    # - Reverse-sorted list
    # - List with duplicate values
    # - Single-element list
    #
    # Explain what happens in each case.

    print("\n=== EDGE CASE TESTS ===")
    print("TODO: Demonstrate and explain edge cases.")
    empty_list = []
    print(f"Empty list: {empty_list}")
    print(f"Bubble Sort: {bubble_sort(empty_list)}")
    print(f"Merge Sort: {merge_sort(empty_list)}")

    sorted_list = [1, 2, 3, 4, 5]
    print(f"Already sorted list: {sorted_list}")
    print(f"Bubble Sort: {bubble_sort(sorted_list)}")
    print(f"Merge Sort: {merge_sort(sorted_list)}")

    reverse_sorted_list = [5, 4, 3, 2, 1]
    print(f"Reverse-sorted list: {reverse_sorted_list}")
    print(f"Bubble Sort: {bubble_sort(reverse_sorted_list)}")
    print(f"Merge Sort: {merge_sort(reverse_sorted_list)}")



if __name__ == "__main__":
    main()