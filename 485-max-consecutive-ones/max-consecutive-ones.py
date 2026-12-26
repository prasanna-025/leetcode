class Solution:
    def findMaxConsecutiveOnes(self, nums: List[int]) -> int:

        current=0

        maxe=0

        for i in nums:
            if i!=0:
                current+=1
                maxe=max(maxe,current)
            else:
                current=0
        return maxe

