word = input().strip()

unique_chars = set(word)
count = len(unique_chars)
if count % 2 == 0:
    print("CHAT WITH HER!")
else:
    print("IGNORE HIM!")
    
    
    
"""
Problem: Codeforces 236A - Boy or Girl
Link: https://codeforces.com/problemset/problem/236/A

Problem Summary:
Given a username consisting of lowercase English letters, determine the user's gender
based on the number of distinct characters. If the count of unique characters is even,
print "CHAT WITH HER!"; otherwise, print "IGNORE HIM!".

Approach & Solution:
Read the input string and strip trailing whitespace. Convert the string into a Python set
to automatically filter out duplicate characters, then calculate the length of the set.
Check if the length is even using the modulo operator (% 2 == 0) and print the corresponding output.

Complexity Analysis:
- Time Complexity: O(n), where n is the length of the username (up to 100).
- Space Complexity: O(1), since the set can hold at most 26 lowercase English letters.
"""
