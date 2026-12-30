from collections import OrderedDict
class Solution:
    def containsNearbyDuplicate(self, nums: list[int], k: int) -> bool:


        dic=OrderedDict({})

        for i,n in enumerate(nums):
            if n not in dic:
                dic[n]=[i]
            else:
                dic[n].append(i)
        for item in dic.values():
            if not item :
                continue
            else:
                for i in range(len(item)):
                    for j in range(i+1, len(item)):
                        if abs(item[i]-item[j])<=k:
                            return True
        return False


        