class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        
        count = defaultdict(int)

        for i in nums:
            count[i] += 1
        final = [[] for _ in range(len(nums) + 1)]
        #number of times can be from 1 - len(nums) (n)
        #count: {element: frequency}
        for j in count:
            final[count[j]].append(j)
        
        master = []
        for i in range(len(final) -1, 0, -1):
            for j in final[i]:
                if len(master) == k:
                    break
                master.append(j)
        return master





