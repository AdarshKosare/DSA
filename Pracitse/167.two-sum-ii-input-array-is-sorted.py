#
# @lc app=leetcode id=167 lang=python3
#
# [167] Two Sum II - Input Array Is Sorted
#

# @lc code=start
class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
    # Two Pointers

    #    left_pt = 0
    #    right_pt = len(numbers) - 1

    #    while left_pt < right_pt:
    #        total = numbers[left_pt] +  numbers[right_pt]

    #        if total == target:
    #            return[left_pt + 1, right_pt]
    #        elif total < target:
    #            left_pt += 1
    #        else : 
    #            right_pt -= 1

    ##hashmap

        hashmap = {}

        for i, num in enumerate(numbers):
            diff = target - num

            if diff in hashmap:
                return [hashmap[diff]+1 , i+1]
            
            hashmap[num] = i
# @lc code=end

