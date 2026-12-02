class Solution:
    def digitSum(self, s: str, k: int) -> str:
        t=s
        while len(t)>k:
            chunks = [t[i:i+k] for i in range(0, len(t), k)]
            t=""
            for i in chunks:
                t+=str(sum(map(int,i)))

        return t