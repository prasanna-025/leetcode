class Solution:
    def check(self, nums: list[int]) -> bool:
        count=0
        arr=nums


        for i in range(len(arr)-1):
            if arr[i]>arr[i+1]:
                count+=1
        if arr[-1]>arr[0]:
            count+=1
        if count<=1:
            return True
        else:
            return False

        