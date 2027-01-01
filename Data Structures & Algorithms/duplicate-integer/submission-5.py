class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:

        aset = set()

        for n in nums:
            if n not in aset:
                aset.add(n)
            else:
                return True
        
        return False
        