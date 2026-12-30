class Solution:
    def containsDuplicate(self, nums: list[int]) -> bool:
        dic={}
        maxnum=0

        for n in nums:
            if n not in dic:
                dic[n]=1
            else:
                dic[n]+=1
            maxnum=max(maxnum, dic[n])

        if maxnum==1:
            return False
        return True
        