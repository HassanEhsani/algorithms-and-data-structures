n , k = map(int, input().split())
scores = list(map(int, input().split()))

kth_score = scores[k - 1]
count = 0
for n in scores:
    if n >= kth_score and n > 0:
        count = count + 1
print(count)





"""
Problem: Codeforces 158A - Next Round
Link: https://codeforces.com/problemset/problem/158/A

Problem Summary:
Given n participants and a rank k, count how many participants advance to the next round.
A participant advances if their score is greater than or equal to the k-th place finisher's
score AND their score is strictly positive (> 0).

Approach & Solution:
Read n and k, then store all n scores in a list. Retrieve the k-th participant's score
using zero-based indexing (scores[k - 1]). Iterate through the scores and increment a counter
for each score that is >= kth_score and > 0. Finally, print the counter.

Complexity Analysis:
- Time Complexity: O(n), where n is the number of participants.
- Space Complexity: O(n), to store the list of n scores.
"""
