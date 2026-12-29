class Solution:
    def isPalindrome(self, s: str) -> bool:
        """

        """
        ast = ''.join(char.lower() for char in s if char.isalnum())
        counter = 0

        while counter < len(ast)//2:
            
            if ast[counter] != ast[len(ast) - 1 - counter]:
                return False

            counter += 1

        return True

        