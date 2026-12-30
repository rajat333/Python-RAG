arr = [1, 2, 3, 4, 5, 2, 4, 6, 7, 8, 9, 10]

# Reverse the array
reversed_arr = arr[::-1]
print(reversed_arr)

# Remove duplicates from the array
unique_arr = list(set(arr))
print(unique_arr)

# Sort the array in ascending order
sorted_arr = sorted(arr)
print(sorted_arr)

# Sort the array in descending order
sorted_arr_desc = sorted(arr, reverse=True)
print(sorted_arr_desc)

# Find the maximum and minimum values in the array
max_value = max(arr)
min_value = min(arr)
print("Maximum value:", max_value)
print("Minimum value:", min_value)

# Find the sum of all elements in the array
sum_of_elements = sum(arr)
print("Sum of elements:", sum_of_elements)

# Find the average of all elements in the array
average = sum_of_elements / len(arr)
print("Average of elements:", average)

# Find the index of a specific element in the array
element_to_find = 4
if element_to_find in arr:
    index_of_element = arr.index(element_to_find)
    print(f"Index of {element_to_find}:", index_of_element)

# Find the frequency of each element in the array
frequency = {}
for element in arr:
    if element in frequency:
        frequency[element] += 1
    else:
        frequency[element] = 1
print("Frequency of elements:", frequency)

# Find the second largest element in the array
unique_sorted_arr = sorted(set(arr))
print("Unique sorted array:", unique_sorted_arr)
if len(unique_sorted_arr) >= 2:
    second_largest = unique_sorted_arr[-2]
    print("Second largest element:", second_largest)

# Find the second smallest element in the array
if len(unique_sorted_arr) >= 2:
    second_smallest = unique_sorted_arr[1]
    print("Second smallest element:", second_smallest)

# Find the second largest and second smallest elements in the array without using built-in functions
def second_largest(arr):
    first = second = float('-inf')
    for num in arr:
        if num > first:
            second = first
            first = num
        elif first > num  and num > second:
            second = num
    return second if second != float('-inf') else None

second_largest_value = second_largest(arr)
print("Second largest element (without built-in functions):", second_largest_value)

# Find the second smallest element in the array without using built-in functions
def second_smallest(arr):   
    first = second = float('inf')
    for num in arr:
        if num < first:
            second = first
            first = num
        elif first < num and num < second:
            second = num
    return second if second != float('inf') else None

second_smallest_value = second_smallest(arr)
print("Second smallest element (without built-in functions):", second_smallest_value)

# Find the second largest and second smallest elements in the array without using built-in functions and without sorting
def second_largest_smallest(arr):
    first_largest = second_largest = float('-inf')
    first_smallest = second_smallest = float('inf')

    for num in arr:
        # For largest
        if num > first_largest:
            second_largest = first_largest
            first_largest = num
        elif first_largest > num > second_largest:
            second_largest = num

        # For smallest
        if num < first_smallest:
            second_smallest = first_smallest
            first_smallest = num
        elif first_smallest < num < second_smallest:
            second_smallest = num

    return (second_largest if second_largest != float('-inf') else None,
            second_smallest if second_smallest != float('inf') else None)   

second_largest_value, second_smallest_value = second_largest_smallest(arr)
print("Second largest element (without built-in functions and without sorting):", second_largest_value)
print("Second smallest element (without built-in functions and without sorting):", second_smallest_value)

#  Array puzzle: Find the missing number in an array of size n containing numbers from 1 to n with one number missing.
def find_missing_number(arr, n):
    expected_sum = n * (n + 1) // 2
    actual_sum = sum(arr)
    return expected_sum - actual_sum

missing_number = find_missing_number([1, 2, 4, 5], 5)
print("Missing number:", missing_number)

# Array puzzle: Find the duplicate number in an array of size n containing numbers from 1 to n with one number duplicated.
def find_duplicate_number(arr, n):
    expected_sum = n * (n + 1) // 2
    print("Expected sum:", expected_sum)
    actual_sum = sum(arr)
    print("Actual sum:", actual_sum)
    return actual_sum - expected_sum

duplicate_number = find_duplicate_number([1, 2, 3, 4, 5, 5], 5)
print("Duplicate number:", duplicate_number)

# Array puzzle: Find the missing and duplicate numbers in an array of size n containing numbers from 1 to n with one number missing and one number duplicated.
def find_missing_and_duplicate(arr, n):
    expected_sum = n * (n + 1) // 2
    actual_sum = sum(arr)
    expected_square_sum = sum(i * i for i in range(1, n + 1))
    actual_square_sum = sum(i * i for i in arr)

    sum_difference = actual_sum - expected_sum
    squared_sum_difference = actual_square_sum - expected_square_sum
    missing_plus_duplicate = squared_sum_difference // sum_difference

    missing_number = (missing_plus_duplicate - sum_difference) // 2
    duplicate_number = (missing_plus_duplicate + sum_difference) // 2

    return missing_number, duplicate_number 

missing_number, duplicate_number = find_missing_and_duplicate([1, 2, 2, 4, 5], 5)
print("Missing number:", missing_number)
print("Duplicate number:", duplicate_number)

# Array puzzle: Find the first non-repeating element in an array.
def first_non_repeating(arr):
    frequency = {}
    for num in arr:
        if num in frequency:
            frequency[num] += 1
        else:
            frequency[num] = 1

    for num in arr:
        if frequency[num] == 1:
            return num
    return None    

first_non_repeating_element = first_non_repeating([1, 2, 3, 2, 1, 4])
print("First non-repeating element:", first_non_repeating_element)

# Array puzzle: Find the first repeating element in an array.
def first_repeating(arr):
    frequency = {}
    for num in arr:
        if num in frequency:
            frequency[num] += 1
        else:
            frequency[num] = 1

    for num in arr:
        if frequency[num] > 1:
            return num
    return None

first_repeating_element = first_repeating([1, 2, 3, 2, 1, 4])
print("First repeating element:", first_repeating_element)  

# Array puzzle: Find the largest and smallest elements in an array without using built-in functions.
def largest_and_smallest(arr):
    largest = smallest = arr[0]
    for num in arr:
        if num > largest:
            largest = num
        elif num < smallest:
            smallest = num
    return largest, smallest

largest, smallest = largest_and_smallest(arr)
print("Largest element (without built-in functions):", largest)
print("Smallest element (without built-in functions):", smallest)

# Array puzzle: Find the second largest and second smallest elements in an array without using built-in functions and without sorting.

def second_largest_and_smallest(arr):
    first_largest = second_largest = float('-inf')
    first_smallest = second_smallest = float('inf')

    for num in arr:
        # For largest
        if num > first_largest:
            second_largest = first_largest
            first_largest = num
        elif first_largest > num > second_largest:
            second_largest = num

        # For smallest
        if num < first_smallest:
            second_smallest = first_smallest
            first_smallest = num
        elif first_smallest < num < second_smallest:
            second_smallest = num

    return (second_largest if second_largest != float('-inf') else None,
            second_smallest if second_smallest != float('inf') else None)

second_largest, second_smallest = second_largest_and_smallest([1, 2, 3, 4, 5])
print("Second largest element:", second_largest)
print("Second smallest element:", second_smallest)

# Array puzzle: Find the missing number in an array of size n containing numbers from 1 to n with one number missing.
def find_missing_number(arr, n):
    expected_sum = n * (n + 1) // 2
    actual_sum = sum(arr)
    return expected_sum - actual_sum    

missing_number = find_missing_number([1, 2, 4, 5], 5)
print("Missing number:", missing_number)    