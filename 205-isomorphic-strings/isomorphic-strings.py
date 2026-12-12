class Solution:
    def isIsomorphic(self, s: str, t: str) -> bool:
        
        mapS = {}
        mapT = {}

        for i in range(len(s)):
            if s[i] in mapS:
                if mapS[s[i]] != t[i]:
                    return False
            
            if t[i] in mapT:
                if mapT[t[i]] != s[i]:
                    return False
            
            mapS[s[i]] = t[i]
            mapT[t[i]] = s[i]
        
        return True

        

       

        