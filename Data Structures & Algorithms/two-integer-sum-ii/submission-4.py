class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        left = 0
        right = 1

        while left < len(numbers) and right < len(numbers):
            if numbers[left] + numbers[right] < target:
                left += 1
                right += 1
            
            elif numbers[left] + numbers[right] > target:
                left -= 1
            
            elif numbers[left] + numbers[right] == target:
                return [left + 1, right + 1]


        
        return []
        