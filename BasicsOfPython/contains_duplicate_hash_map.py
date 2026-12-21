"""Check whether a list contains duplicate values using a hash map.

Time complexity: O(n) average, because each dictionary operation is O(1)
on average and the list is traversed a constant number of times.
Space complexity: O(n), for storing the values and their counts.
"""


class Solution:
    def containsDuplicate(self, nums: list[int]) -> bool:
        num_to_count = {}
        for i in range(len(nums)):
            if nums[i] in num_to_count:
                num_to_count[nums[i]] = num_to_count[nums[i]] + 1
            else:
                num_to_count[nums[i]]= 1
        
        for count in num_to_count.values():
            if count > 1:
                return True
        return  False 




if __name__ == "__main__":
    result = Solution().containsDuplicate([1, 2, 3, 4])
    print(result)  # False