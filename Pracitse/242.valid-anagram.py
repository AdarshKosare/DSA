#
# @lc app=leetcode id=242 lang=python3
#
# [242] Valid Anagram
#

# @lc code=start
class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        # brute:
        # return len(s) == len(t) and sorted(s) == sorted(t)

        #optimal

        if len(s)!=len(t):
            return False
        
        count = {}

        for  char in s:
            count[char] = count.get(char,0) + 1

        for char in t:
            if char not in count:
                return False
            count[char] -= 1

            if count[char] < 0:
                return False
            
        return True
        
# @lc code=end

