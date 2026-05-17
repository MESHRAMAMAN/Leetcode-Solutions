class Solution:
    def containsDuplicate(self, nums):
        return len(nums) != len(set(nums))


# Example usage
nums = [1, 2, 3, 1]

sol = Solution()
print(sol.containsDuplicate(nums))