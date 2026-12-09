class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        s1=len(s)
        t1=len(t)
        if(s1!=t1):
            return False
        else:
            s2="".join(sorted(s))
            t2="".join(sorted(t))
            # n=0
            for i in range(len(s)):
                if(s2[i]!=t2[i]):
                    return False
        return True
                
        