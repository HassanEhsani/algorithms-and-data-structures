for i in range(5):
    row = list(map(int,input().split()))
    if 1 in row:
        target_row = i
        target_col = row.index(1)
        
ver_moves = abs(target_row - 2)
hor_moves = abs(target_col - 2)
print(ver_moves + hor_moves)

"""
Problem: Codeforces 263A - Beautiful Matrix
Link: https://codeforces.com/problemset/problem/263/A

Problem Summary:
Given a 5x5 matrix consisting of 24 zeroes and a single number 1, find the minimum
number of adjacent row or column swaps required to move the number 1 to the center
of the matrix (row 3, column 3 in 1-based indexing; row 2, column 2 in 0-based indexing).

Approach & Solution:
Iterate through the 5 rows using 0-based indexing. Read each row as a list of integers.
When 1 is found, record its row index and find its column index using .index(1).
Finally, compute the Manhattan distance to the center (2, 2) using abs(target_row - 2) + abs(target_col - 2).

Complexity Analysis:
- Time Complexity: O(1), since the matrix size is strictly fixed at 5x5 (25 elements).
- Space Complexity: O(1), storing only a single row of 5 integers at a time.
"""
