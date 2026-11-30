# Unit 7 Discussion: Sorting Algorithms

## Overview

This assignment compares Bubble Sort and Merge Sort.

## Learning Objectives

- Implement Bubble Sort
- Implement Merge Sort
- Understand divide-and-conquer
- Compare algorithm efficiency

## Requirements

1. Test Bubble Sort and Merge Sort.
2. Use multiple datasets.
3. Demonstrate edge cases.
4. Analyze performance.
5. Create a real-world sorting example.

## Discussion Board Reflection

After completing the programming assignment, add this reflection to your initial discussion post in LEO.

Your reflection should be approximately 150–200 words and address the following questions:

1. What concepts or skills did you learn while completing this assignment?
I learned how to implement bubble and merge sort algorithms. Bubble sort works by comparing adjacent elements and swapping them when they are out of order, while merge sort uses a divide-and-conquer approach by recursively splitting them into smaller portions, then sorting those portions, and finally merging them back together. I also learned how divide-and-conquer can improve sorting algorithm efficiency, especially with larger datasets. 

2. What challenges did you encounter, and how did you overcome them?
I struggled with understanding how merge sort manages the recursive calls and combines the smaller lists back into a single sorted list. Keeping track of the indices used to compare and append elements in the merge function also requires careful attention to ensure that no values were lost or left out. I overcame these challenges by breaking the process down into smaller steps, understanding how each half was sorted individually, and then how the merge function combined them.

3. Compare and constrast each sorting algorithm based on efficiency differences, tradeoffs made, and when to each.
Bubble and merge sort both sort elements into ascending order, but they differ in approach and efficiency. Bubble sort repeatedly compares adjacent elements and swaps until the list is sorted. Bubble sort has an average and worst time complexity of O(n^2). Merge Sort uses a divide-and-conquer approach, recursively dividing a list into smaller portions before merging the sorted portions back together. Merge sort has a time complexity of O(n log n), which makes it more efficient than bubble sort for large data sets. 