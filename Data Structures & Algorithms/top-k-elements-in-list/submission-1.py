class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:

        # Frequency of elements

        feq = {}

        for i in nums:
            if i in feq:
                feq[i] += 1
            else:
                feq[i] = 1
        
        my_set = set(list(feq.values()))

        rev_feq = {}

        for key , v in feq.items():

            if v in rev_feq:
                rev_feq[v].append(key)
            else:
                rev_feq[v] = [key]

        output = []

        while len(output) < k:
            _max = max(my_set)
            output = output + rev_feq[_max]
            my_set.remove(_max)

            if len(output) == k:
                return output