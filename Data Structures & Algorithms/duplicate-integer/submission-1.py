class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        

        # Will use set to add elements and check if element in the set return true else false

        if len(nums) == 1:
            return False

        my_s = set()

        for i in nums:

            if i in my_s:
                return True
            else:
                my_s.add(i)

        return False