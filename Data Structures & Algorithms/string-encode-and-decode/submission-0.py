class Solution:

    def encode(self, strs: List[str]) -> str:
        wrd= ""

        for wd in strs:
            wrd += str(len(wd))+ "#" + wd

        print(wrd)
        return wrd
    def decode(self, s: str) -> List[str]:
        dec_lst = []
        i=0

        while i<len(s):
            j=i

            while s[j]!="#":
                j+=1

            length = int(s[i:j])
            wrd = s[j+1:j+1+length]

            dec_lst.append(wrd)
            i = j+1+length

        return dec_lst

            

