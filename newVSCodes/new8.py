def max_unique_sum(nums):
    seen = set()
    left = 0
    current_sum = 0
    max_sum = 0

    for right in range(len(nums)):
        while nums[right] in seen:
            seen.remove(nums[left])
            current_sum -= nums[left]
            left += 1
        
        seen.add(nums[right])
        current_sum += nums[right]
        max_sum = max(max_sum, current_sum)
    
    return max_sum
nums = [1, 2, 3, 5,6,7,1,2,100]
print(max_unique_sum(nums))