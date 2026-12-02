class Solution:
    def reverseDegree(self, s: str) -> int:
        su=0
        for i in range(len(s)):
            su+=(i+1)*(ord('z')-ord(s[i])+1)

        return su

