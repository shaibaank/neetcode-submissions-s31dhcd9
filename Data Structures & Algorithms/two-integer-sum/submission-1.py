class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        pm = {}
        for i,n in enumerate(nums):
            diff = target - n
            if diff in pm:
                return [pm[diff],i]
            pm[n]=i



        # target - n, minus jisse karre woh n hai and wo n 
        # ki value already hashmap or nenumerate me saved hai
        # so return index of diff and index of n which is same as 
        # i