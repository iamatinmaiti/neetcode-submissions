class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:


        adict = {}
        my_set = set()
        
        for i in nums:
            my_set.add(i)
            if i in adict:
                adict[i] += 1
            else:
                adict[i] = 1
        

        while k > 0:

            m = max(my_set)
            v = adict[m]
            k = k - v
            my_set.remove(m)
        
        return m



            
        