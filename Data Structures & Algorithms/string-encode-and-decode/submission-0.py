class Solution:

    
    def encode(self, strs: List[str]) -> str:
        res=""
        for i in range(0,len(strs)):
            res += f"{len(strs[i])}#{strs[i]}"
        # print(str)
        return res
        

            

    def decode(self, s: str) -> List[str]:
        l = []
        i = 0

        while i < len(s):
            j = i

            while s[j] != "#":
                j += 1

            num = int(s[i:j])

            string1 = s[j+1:j+1+num]
            l.append(string1)

            i = j + 1 + num

        return l

        