class Solution:
    def compress(self, chars: list[str]) -> int:
        res=[]
        prev=chars[0]
        res.append(prev)
        counter=1
        
        for c in range(1, len(chars)):
            if chars[c]==prev:
                counter+=1
            else:
                if counter!=1:
                    strcounter=str(counter)
                    strcounter=list(strcounter)
                    res+=strcounter
                    counter=1
                res.append(chars[c])
            prev=chars[c]
        
        if counter!=1:
            strcounter=str(counter)
            strcounter=list(strcounter)
            res+=strcounter
        chars[:]=res
        return len(chars)



            


        