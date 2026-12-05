class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count = dict()
        b = 0
        for n in nums:
            count[n] = count.get(n,0) + 1
        new_numms = list(count.keys())
        for i in range(k):
            for l in range(len(new_numms)-1):
                nl0 = new_numms[l]
                nl1 = new_numms[l+1]
                if count[new_numms[l]] >= count[new_numms[l+1]]:
                    new_numms[l+1] = nl0
                    new_numms[l] = nl1
        return new_numms[-k:]