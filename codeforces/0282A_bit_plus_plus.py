n = int(input())
x = 0

for _ in range(n):
    statement = input().strip()
    if "+" in statement:
        x = x + 1
    else:
        x = x - 1
print(x)


"""
Problem: Codeforces 282A - Bit++
Link: https://codeforces.com/problemset/problem/282/A

Problem Summary:
Given n statements in the Bit++ programming language (containing a single variable x
initialized to 0, and operations ++ or -- in any order), calculate the final value of x.

Approach & Solution:
Initialize x to 0 and iterate n times. For each statement, check if "+" is present
in the string. If true, increment x by 1; otherwise, decrement x by 1. Print x at the end.

Complexity Analysis:
- Time Complexity: O(n), where n is the number of statements.
- Space Complexity: O(1), processing each statement on the fly.
"""
