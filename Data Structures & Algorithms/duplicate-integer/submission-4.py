class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        seen = set()
        for i in nums:
            if i in seen:
                return True
            seen.add(i)
        return False

#  for loop runs n times for each 
#  element in nums so tc=O(n)
#  if i in seen performs lookup
#  operation so constant TC so over all its 
#  big O of n and similarly space is also
#  big O of n as the size of set increases as 
#  n elements of nums increases so more memeory 