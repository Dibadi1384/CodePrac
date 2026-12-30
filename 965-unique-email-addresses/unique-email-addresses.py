class Solution:
    def numUniqueEmails(self, emails: list[str]) -> int:
        dic={}
        for e in emails:
            pi=e.find("+")
            ai=e.find("@")
    
            domain=e[ai:len(e)]
            if pi>0:
                name=e[0:pi]
            else:
                name=e[0:ai]

            splitname=name.split(".")

            newname="".join(splitname)
            newmail=newname+domain
            dic[newmail]=newmail
        return len(dic)

        