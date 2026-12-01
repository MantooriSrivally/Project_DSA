class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        res={}
        for letters in strs:
            key="".join(sorted(letters))
            if key not in res:
                res[key]=[]
            res[key].append(letters)
        return list(res.values())