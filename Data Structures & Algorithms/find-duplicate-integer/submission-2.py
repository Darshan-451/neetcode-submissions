class Solution:
    def findDuplicate(self, nums: List[int]) -> int:
        Hashset = set()
        for num in nums:
            if num in Hashset:
                return num

            Hashset.add(num)
        return -1
        