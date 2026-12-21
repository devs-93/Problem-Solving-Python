"""Two Sum using brute force.

Time complexity: O(n^2)
Space complexity: O(1), excluding the returned result.
"""


class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        for i in range(len(nums)):
            for j in range(i + 1, len(nums)):
                if nums[i] + nums[j] == target:
                    return [i, j]
        raise ValueError("No pair adds up to the target")


if __name__ == "__main__":
    result = Solution().twoSum([2, 7, 11, 15], 9)
    print(result)  # [0, 1]
