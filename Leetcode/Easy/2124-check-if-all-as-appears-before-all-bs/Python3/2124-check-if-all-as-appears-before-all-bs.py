class Solution:
    def checkString(self, s: str) -> bool:
        ac=-1
        bc=101
        for i in range(len(s)):
            if s[i]=='a':
                ac=i
            if s[i]=='b':
                bc=i

            if ac>bc:
                return False

        return True