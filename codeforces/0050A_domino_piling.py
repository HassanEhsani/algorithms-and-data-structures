n, m = map(int, input().split())
print((n * m) // 2)



"""
Problem: Codeforces 50A - Domino piling
Link: https://codeforces.com/contest/50/problem/A

Problem Summary:
Given a rectangular board of M x N squares and an unlimited number of 2 x 1 domino pieces,
find the maximum number of dominoes that can be placed on the board without overlapping.

Approach & Solution:
Read M and N from the single line of input. Since the total area of the board is M * N
squares and each domino covers 2 squares, the maximum number of dominoes is the integer
division of (M * N) by 2 using the // operator.

Complexity Analysis:
- Time Complexity: O(1), simple arithmetic calculation.
- Space Complexity: O(1), constant memory usage.
"""
