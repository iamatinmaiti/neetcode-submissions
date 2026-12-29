class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:

        result_dict = {}
        
        if len(strs) in [0, 1]:
            return [strs]
        
        else:

            # create a list of key (value), value (dict)

            for i in range(len(strs)):

                my_char = [0]*26

                for j in strs[i]:
                    index = ord(j) - ord('a')
                    my_char[index] = my_char[index] + 1

                my_char = str(my_char)
        
                if my_char not in result_dict:
                    result_dict[my_char] = [strs[i]]
                else:
                    result_dict[my_char].append(strs[i])

            return list(result_dict.values())






