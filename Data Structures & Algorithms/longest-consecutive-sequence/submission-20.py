class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        
        if not nums:
            return 0
        
        
        
        clist=[]
        count = 1
        nums.sort()
        i = 0
        while i < len(nums)-1:
            if int(nums[i+1]) - int(nums[i]) == 1:
                count += 1
            elif int(nums[i+1]) - int(nums[i]) == 0:
                count += 0
            else:
                clist.append(count)
                count = 1
            i += 1
        clist.append(count)
        clist.sort(reverse=True)


        return clist[0]
                    