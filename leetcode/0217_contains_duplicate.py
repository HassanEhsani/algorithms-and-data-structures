class Solution:
    def containsDuplicate(self, nums: list[int]) -> bool:
        unique_numbers = set(nums)
        if len(nums) > len(unique_numbers):
            return True
        else:
            return False
        
        
        
"""
Problem: LeetCode 217 - Contains Duplicate
Link: https://leetcode.com/problems/contains-duplicate/

Problem Summary:
Given an integer array nums, return True if any value appears at least twice in the
array, and return False if every element is distinct.

Approach & Solution:
Convert the input list nums into a Python set, which automatically removes any duplicate
elements. Compare the length of the original list with the length of the set. If the
original list is longer, a duplicate existed and we return True; otherwise, return False.

Complexity Analysis:
- Time Complexity: O(n), where n is the length of nums (building a set takes linear time).
- Space Complexity: O(n), to store the unique elements in the set.
"""
