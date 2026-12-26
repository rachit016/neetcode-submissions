class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        
        d={}

        for word in strs:
            key_list = sorted(word)
            key = ''.join(key_list)
            if key in d:
                d[key].append(word)

            else:
                d[key]=[word]

        return list(d.values())