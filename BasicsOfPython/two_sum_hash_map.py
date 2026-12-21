"""Two Sum starter template using a hash map.

Goal: O(n) average time and O(n) extra space.
"""

class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        num_to_index = {}
        for index, number in enumerate(nums):
            complement = target - number
            if complement in num_to_index:
                return [num_to_index[complement], index]
            num_to_index[number] = index
        raise ValueError("No pair adds up to the target")


if __name__ == "__main__":
    # Try your implementation with a test case, for example:
    print(Solution().twoSum([2, 7, 11, 15], 9))
    
