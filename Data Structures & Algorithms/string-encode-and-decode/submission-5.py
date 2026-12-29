class Solution:

    def encode(self, strs: List[str]) -> str:
        
        
        encoded_sr = ""

        if len(strs) == 0:
            return "#EMPTY#"

        for i in range(len(strs)):

            if len(strs) - 1 != i:
                encoded_sr = encoded_sr + str(len(strs[i])) + "/" + strs[i]
            else:
                encoded_sr = encoded_sr + str(len(strs[i])) + "/" + strs[i]
        
        return encoded_sr
            

    def decode(self, s: str) -> List[str]:

        if s == "#EMPTY#":
            return []

        res, i = [], 0
        while i < len(s):
            slash = s.find("/", i)
            length = int(s[i:slash])
            res.append(s[slash + 1 : slash + 1 + length])
            i = slash + 1 + length
        return res