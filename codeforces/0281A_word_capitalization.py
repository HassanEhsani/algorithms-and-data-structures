word = input().strip()
first_char = word[0].upper()
rest_of_word = word[1:]
print(first_char + rest_of_word)




"""
Problem: Codeforces 281A - Word Capitalization
Link: https://codeforces.com/problemset/problem/281/A

Problem Summary:
Given a non-empty word consisting of uppercase and lowercase English letters, capitalize
its first letter while leaving all other letters in the word completely unchanged.

Approach & Solution:
Read the input string and strip trailing whitespace. Convert the first character (word[0])
to uppercase using .upper() and concatenate it with the remaining substring (word[1:]).
Avoid built-in .capitalize() because it lowercases the rest of the string.

Complexity Analysis:
- Time Complexity: O(n), where n is the length of the word (string slicing and concatenation).
- Space Complexity: O(n), to construct the new capitalized string.
"""
