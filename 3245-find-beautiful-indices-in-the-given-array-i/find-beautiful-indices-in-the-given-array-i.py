from bisect import bisect_left, bisect_right

class Solution:
    def beautifulIndices(self, s: str, a: str, b: str, k: int) -> List[int]:
        ai=[]
        bj=[]
        for n in range(0, len(s)):
            if s[n:n+len(a)]==a:
                ai.append(n)
            if s[n:n+len(b)]==b:
                bj.append(n)

        res=[]
        if not bj:
            return []
        for i in ai:
            target=i-k
            #-i<=k-i   j>=i-k
            index=bisect.bisect_left(bj, target)
          
            if index<len(bj) and abs(bj[index]-i)<=k:
                    res.append(i)
        return res

            


        