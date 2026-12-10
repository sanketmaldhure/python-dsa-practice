def two_sum(numbers, target):
    """
    Given an array of integers 'numbers' and an integer 'target', return the indices of the two numbers such that they add up to 'target'.
    
    :param numbers: List[int] - A list of integers.
    :param target: int - The target sum.
    :return: List[int] - A list containing the indices of the two numbers that add up to 'target'.
    """
    num_to_index = {}
    
    for index, num in enumerate(numbers):
        complement = target - num
        if complement in num_to_index:
            return [num_to_index[complement], index]
        num_to_index[num] = index
    
    return []  # Return an empty list if no solution is found.