class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:
        if nums is None:
            return 0

        unq_pos = 0
        for i in range(1, len(nums)):
            if nums[i] != nums[unq_pos]:
                unq_pos+=1
                nums[unq_pos] = nums[i]

        return unq_pos+1
    