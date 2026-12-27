n = int(input())

for _ in range(n):
    word = input().strip()
    if len(word) > 10:
        print(f"{word[0]}{len(word) - 2}{word[-1]}")
    else:
        print(word)
        
        
"""
Problem: Codeforces 71A - Way Too Long Words
Link: https://codeforces.com/problemset/problem/71/A

Problem Summary:
Given n words, replace any word whose length is strictly greater than 10 
with a special abbreviation: <first_letter><middle_char_count><last_letter>.
Words with length <= 10 remain unchanged.

Approach & Solution:
Read the integer n, then iterate n times. For each word, strip whitespace 
and check if len(word) > 10. If true, format the output using Python f-strings 
with indexing (word[0] and word[-1]). Otherwise, print the word as is.

Complexity Analysis:
- Time Complexity: O(n), where n is the number of words (string length & indexing are O(1)).
- Space Complexity: O(L), where L is the length of the longest single word (processed on the fly).
"""