class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:

        # have to retrain order
        # we can get the frequency
        # use freq number to reverse dict

        if k > len(nums):
            return []
        
        if k == len(set(nums)):
            return list(set(nums))
        
        adict= {}

        for i in nums:
            if i in adict:
                adict[i] += 1
            else:
                adict[i] = 1
        
        reverse_dict = {}

        for key, v in adict.items():

            if v in reverse_dict:
                reverse_dict[v].append(key)
            else:
                reverse_dict[v] = [key]
        
        output = []


        for i in range(k):

            target = max(reverse_dict)
            output = output + reverse_dict[target]
            del reverse_dict[target]

            if len(output) == k:
                return output
            
            
        
        return output
