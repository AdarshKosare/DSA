#
# @lc app=leetcode id=1 lang=python3
#
# [1] Two Sum
#

# @lc code=start
class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        # brute  force:

        # for i in range(len(nums)):
        #     for j in range (i+1, len(nums)):
        #         if nums[i]+nums[j] == target :
        #             return [i, j]

        # optimized approach
        hashmap = {}
        
        for i, num in enumerate(nums):
            diff = target - num

            if diff in hashmap:
                return [hashmap[diff] , i]
            
            hashmap[num] = i
        
# @lc code=end

