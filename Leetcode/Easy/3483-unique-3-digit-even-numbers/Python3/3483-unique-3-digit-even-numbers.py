class Solution:
    def totalNumbers(self, digits: List[int]) -> int:
        l=[]
        for i in range(len(digits)):
            for j in range(len(digits)):
                for k in range(len(digits)):
                    if digits[k]%2 == 0 and digits[i]!=0 and i!=j and j!=k and i!=k:
                        num = digits[i]*100 + digits[j]*10 + digits[k]
                        l.append(num)

        return len(set(l))