class Solution:
    def removeDuplicates(self, nums: list[int]) -> int:
        i : int = 0
        k : int = 1 # count of unique elements
        for j in range(1,len(nums)):
            if nums[i] != nums[j]:
                i += 1
                nums[i] = nums[j]
                k += 1
            else:
                j += 1 

        return k  