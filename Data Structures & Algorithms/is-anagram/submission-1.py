class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        count1 = dict()
        count2 = dict()
        for l in s:
            if l in count1:
                count1[l] += 1
            else:
                count1[l] = 1

        for l in t:
            if l in count2:
                count2[l] += 1
            else:
                count2[l] = 1        
        if count1 == count2:
            return True
        return False
        