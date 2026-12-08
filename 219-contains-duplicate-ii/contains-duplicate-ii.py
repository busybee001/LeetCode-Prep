class Solution:
    def containsNearbyDuplicate(self, nums: list[int], k: int) -> bool:
        hashmap = {}

        for i, x in enumerate(nums):
            if x in hashmap:
                distance = i - hashmap[x]

                if distance <= k:
                    return True

            hashmap[x] = i
        return False