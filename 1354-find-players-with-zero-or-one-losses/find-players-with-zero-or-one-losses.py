from sortedcontainers import SortedDict
class Solution:
    def findWinners(self, matches: list[list[int]]) -> list[list[int]]:
        player={}

        for m in matches:
            w,l=m[0],m[1]

            if w not in player:
                player[w]=0
            
            if l in player:
                player[l]+=1
            else:
                player[l]=1  

        a1=[]
        a2=[]
        for p in player:
            if player[p]==0:
                a1.append(p)
            if player[p]==1:
                a2.append(p)
        a1.sort()
        a2.sort()
        return [a1, a2]
            
           