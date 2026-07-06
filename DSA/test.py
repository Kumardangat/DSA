def move_zeroes(nums):
    insert_pos = 0
    
    # Step 1: Move all non-zero elements to the front
    for num in nums:
        if num != 0:
            nums[insert_pos] = num
            insert_pos += 1
            
    # Step 2: Fill the rest of the array with zeros
    while insert_pos < len(nums):
        nums[insert_pos] = 0
        insert_pos += 1
        
    return nums

# Test with the sample input
sample_input = [0, 1, 0, 3, 12]
print(move_zeroes(sample_input)) 
# Output: [1, 3, 12, 0, 0]