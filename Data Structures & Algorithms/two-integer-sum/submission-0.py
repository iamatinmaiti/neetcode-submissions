class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:

        # nums[i] + nums[j] == target and i != j
        # return smaler index first

        adict = {}

        for i in range(len(nums)):
            if target - nums[i] in adict:
                j = adict[target - nums[i]]
                if j > i:
                    return [i, j]
                else:
                    return [j, i]
            else:
                adict[nums[i]] = i
        