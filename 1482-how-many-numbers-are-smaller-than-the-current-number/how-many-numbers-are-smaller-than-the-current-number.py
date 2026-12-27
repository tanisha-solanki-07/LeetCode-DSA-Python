class Solution:
    def smallerNumbersThanCurrent(self, nums: list[int]) -> list[int]:
        x:list[int] =[] #empty list
        for i in range(len(nums)):
            count:int = 0
            for j in range(len(nums)):
                if(nums[i] > nums[j]):
                    count += 1
            x.append(count) #add new count everytime to list
        return x   

