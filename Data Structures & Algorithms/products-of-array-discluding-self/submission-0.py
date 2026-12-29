class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        
     # preorder product and the multiply by post order

        pre = post = 1
        output = [1]

        for i in range(1, len(nums)):

            pre = pre*nums[i-1]
            output.append(pre)
        

        for i in range(len(nums)-2, -1, -1):

            post = post*nums[i+1]
            output[i] = output[i]*post
        
        return output
