class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        r=""
        s=sorted(strs)
        if not s or not s[0] or not s[-1]:
            return ""
        if(s[0][0]!=s[-1][0]):
            return r
        elif(s[0]==s[len(s)-1]):
            r=s[0]
            return r
        else:
            min1=min(len(s[0]),len(s[-1]))
            for i in range(min1):
                if(s[0][i]==s[-1][i]):
                    r=r+s[0][i]
                else:
                    break
        return r
        