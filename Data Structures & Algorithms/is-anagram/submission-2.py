class Solution:
    def isAnagram(self, s: str, t: str) -> bool:

        s_dict = {}
        t_dict = {}

        for v in s:
            if v not in s_dict:
                s_dict[v] = 1    
            else:
                s_dict[v] += 1
        
        for v in t:
            if v not in t_dict:
                t_dict[v] = 1    
            else:
                t_dict[v] += 1
        
        if s_dict == t_dict:
            return True
        
        return False
        

        