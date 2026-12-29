nam1 = input().strip().lower()
nam2 = input().strip().lower()


if nam1 < nam2:
    print(-1)
elif nam1 > nam2:
    print(1)
else:
    print(0)
    
    
"""
Problem: Codeforces 112A - Petya and Strings
Link: https://codeforces.com/problemset/problem/112/A

Problem Summary:
Given two strings of equal length consisting of uppercase and lowercase Latin letters,
compare them lexicographically ignoring letter case. Print -1 if the first string is
smaller, 1 if the second string is smaller, and 0 if they are equal.

Approach & Solution:
Read both strings, strip trailing whitespace, and convert both to lowercase using .lower().
Then perform direct lexicographical comparison using standard comparison operators (<, >)
to print -1, 1, or 0 accordingly.

Complexity Analysis:
- Time Complexity: O(n), where n is the length of the strings (up to 100).
- Space Complexity: O(n), to store the lowercased versions of the two input strings.
"""
