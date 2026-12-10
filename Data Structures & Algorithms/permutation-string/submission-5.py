class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        l1 = len(s1)
        l2 = len(s2)
        s1_count = [0]*26
        s2_count = [0]*26
        if l1 > l2:
            return False
        for i in range(l1):
            s1_count[ord(s1[i]) - ord('a')] +=1
            s2_count[ord(s2[i]) - ord('a')] +=1
        if s1_count == s2_count:
            return True
        for i in range(l1,l2):
            s2_count[ord(s2[i]) - ord('a')] +=1
            s2_count[ord(s2[i-l1]) - ord('a')] -=1
            if s1_count == s2_count:
              return True
        return False
        