class Solution:
    def isPalindrome(self, s: str) -> bool:
        smod = "".join(i for i in s if i.isalnum())
        smod_1 = smod.lower()
        s_rev = smod_1[::-1]
        return s_rev == smod_1