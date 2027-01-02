class Solution:
    def rearrangeArray(self, nums: list[int]) -> list[int]:
        pos=0
        neg=1
        result=[0]*len(nums)

        for i in range(len(nums)):
            if nums[i]>0:
                result[pos]=nums[i]
                pos+=2
            elif nums[i]<0:
                result[neg]=nums[i]
                neg+=2




        return result
        