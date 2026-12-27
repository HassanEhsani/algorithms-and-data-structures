n = int(input())
count = 0

for _ in range(n):
    x,y,z = map(int, input().split())
    if x + y + z >= 2:
        count = count + 1
print(count)


"""
Problem: Codeforces 231A - Team
Link: https://codeforces.com/problemset/problem/231/A

Problem Summary:
Three friends (Petya, Vasya, and Tonya) participate in a programming contest with n problems.
They will implement a problem only if at least two of them are sure about the solution.
Given n lines of three binary integers (1 = sure, 0 = not sure), determine the total number
of problems they will solve.

Approach & Solution:
Initialize a counter to 0. Read the integer n, then loop n times. In each iteration,
read the three space-separated integers using map(int, input().split()). If their sum
is greater than or equal to 2, increment the counter. Finally, print the total count.

Complexity Analysis:
- Time Complexity: O(n), where n is the number of problems (each line is processed in O(1) time).
- Space Complexity: O(1), as we process each line on the fly without storing the entire input.
"""
