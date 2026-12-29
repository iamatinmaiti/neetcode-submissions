class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        """
        
        """
        output = []
        adict = {}

        for i in range(len(nums)):
            if target - nums[i] not in adict:
                adict[target - nums[i]] = i
        
        for i in range(len(nums)):
            if nums[i] in adict:
                if i != adict[nums[i]]:
                    output = [i, adict[nums[i]]]

        return sorted(output)
