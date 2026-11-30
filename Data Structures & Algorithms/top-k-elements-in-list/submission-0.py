class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        dic_nums = Counter(nums)
        sorted_list = sorted(dic_nums.keys(), key = lambda num: dic_nums[num], reverse=True)
        return sorted_list[:k]