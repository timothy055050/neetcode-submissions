class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        dict_1 = {}
        for i in strs:
            key_1 = "".join(sorted(i))
            if key_1 not in dict_1:
                dict_1[key_1] = []
            dict_1[key_1].append(i)
        return list(dict_1.values())