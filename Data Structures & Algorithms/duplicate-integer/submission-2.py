class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        freq = {}

        for char in nums:
            if char in freq:
                return True

            freq[char]=1
        return False
        