"""Find two numbers that add up to the target using list searches.

For each number, search the remaining list for its complement. The search
and index lookup can each take O(n), so the total time is O(n^2).

Time complexity: O(n^2)
Space complexity: O(n) peak temporary space from list slicing
"""


class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        for i in range(len(nums)):
            complement = target - nums[i]
            if complement in nums[i + 1:]:
                return [i, nums.index(complement, i + 1)]

        raise ValueError("No pair adds up to the target")


if __name__ == "__main__":
    result = Solution().twoSum([2, 7, 11, 15], 9)
    print(result)  # [0, 1]