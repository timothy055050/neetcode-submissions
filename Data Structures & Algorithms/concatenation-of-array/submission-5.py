class Solution:
    def getConcatenation(self, nums: List[int]) -> List[int]:

        ans = []
        
        for i in range(2*len(nums)):
            
            if i <= len(nums)-1:
                ans.append(nums[i])
            elif i > len(nums)-1:
                ans.append(nums[i-len(nums)])
        
        return ans        