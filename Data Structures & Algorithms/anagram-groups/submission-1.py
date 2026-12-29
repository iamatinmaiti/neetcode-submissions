class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:

        # create a list for a -> 0 to z -> 25

    
        adict = {}

        for i in strs:
            alpha = [0 for i in range(26)]

            for j in i:
                val = ord(j) - ord('a')
                alpha[val] += 1
            
            if str(alpha) in adict:
                adict[str(alpha)].append(i)
            else:
                adict[str(alpha)] = [i]
        
        return list(adict.values())




           


        