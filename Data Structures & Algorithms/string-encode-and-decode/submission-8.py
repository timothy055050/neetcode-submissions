class Solution:

    def encode(self, strs: List[str]) -> str:
        result = []
        for x in strs:
            result.append(f"{len(x)}#{x}")
        return "".join(result)

    def decode(self, s: str) -> List[str]:    
        i=0
        j=i
        totlength = 0
        back = []

        while totlength < len(s):

            while s[j] != "#":
                j += 1
        
            length = int(s[i:j])
            back.append(s[j+1:length+j+1])
            i = length + j + 1
            totlength = length + j + 1
            j = i
        return back