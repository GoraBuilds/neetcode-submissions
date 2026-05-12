class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        
        #sorted(s)
       #sorted(t)
        if sorted(s) == sorted(t):
            return True
        else:
            return False
        #for i in s:
            #for c in t:
                #if Counter(i) == Counter(c):
                   # return True
                #else:
                  #  return False