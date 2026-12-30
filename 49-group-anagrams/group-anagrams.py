from collections import OrderedDict
class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        dic=OrderedDict({})
        for s in strs:
            orgs=s
            s=sorted(s)
            news="".join(s)
            if news not in dic:
                dic[news]=[orgs]
            else:
                dic[news].append(orgs)

        res=[]
        for item in dic.values():
            arr=[]
            for i in item:
                arr.append(i)
            res.append(arr)
        return res



        