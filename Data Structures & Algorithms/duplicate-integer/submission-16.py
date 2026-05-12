class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        
        #convert the array to a set, which remove duplicates
        #unique_elements = set(nums)
        #if the lenght of the set is less than the legth of the original array,it means duplicate were present
        #return len(unique_elements) < len(nums)

        duplicates = set()

        for num in nums:
            if num in duplicates:
                return True
            duplicates.add(num)
        return False
