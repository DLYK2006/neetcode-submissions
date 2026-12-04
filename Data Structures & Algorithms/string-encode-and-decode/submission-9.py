class Solution:

    def encode(self, strs: List[str]) -> str:
        code=""
        for i in strs:
            for character in i:
                code+=str(ord(character))
                code+=","
            code+="#,"

        return code

    def decode(self, s: str) -> List[str]:
        result=[]
        temp=""
        rtemp=""

        i=0
        while i!=len(s):
            if s[i]!="#" and s[i]!=",":
                temp+=s[i]
            elif s[i]==',' and len(temp)!=0:
                rtemp+=chr(int(temp))
                temp=""
            elif s[i]=="#":
                result.append(rtemp)
                rtemp=""
            i+=1
        
        return result



        

