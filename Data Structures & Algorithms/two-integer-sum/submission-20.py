class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:

        nums_dic = {}  #{diff:index}

        for i, j in enumerate(nums):
            
            diff = target - nums[i]
            
            if diff in nums_dic:
                return [nums_dic[diff],i]
            
            nums_dic[j] = i  #nums_dic[key] = value   
        