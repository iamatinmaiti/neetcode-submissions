class Solution:
    def isValid(self, s: str) -> bool:
        
        if len(s) <= 1:
            return False

        adict = {
            ')':'(',
            '}':'{', 
            ']':'['
        }

        s_stack = []

        for i in range(len(s)):
            if s[i] in adict.values():
                s_stack.append(s[i])
            else:
                if len(s_stack) == 0:
                    return False
                else:
                    item = s_stack.pop()
                    if adict[s[i]] != item:
                        return False
            
        return True and len(s_stack) == 0

        