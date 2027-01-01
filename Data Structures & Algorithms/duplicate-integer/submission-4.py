class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:

        atup = set()

        for n in nums:
            if n not in atup:
                atup.add(n)
            else:
                return True
        
        return False
        