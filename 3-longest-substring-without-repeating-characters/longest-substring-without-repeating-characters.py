class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        if not s:
            return 0
        l,r=0,0
        window={}
        maxwindow=1
        while r<len(s):
            #print(window)
            if s[r] not in window:
                window[s[r]]=1
                r+=1
                maxwindow=max(maxwindow, r-l)
            else:
                del window[s[l]]
                l+=1
                #r=l
              
        return maxwindow
            
            
        