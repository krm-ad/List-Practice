import random
 
 
#1
def get_average(numbers):
    total = 0
    for item in numbers:
        total += item
    return total / len(numbers)
 
 
def task_1():
    n = int(input("1) n = "))
    numbers = []
    for i in range(n):
        numbers.append(random.randint(0, 100))
 
    average = get_average(numbers)
    print("Values:", *numbers)
    print("Average:", average)
 
    result = []
    for item in numbers:
        if item <= average:
            result.append(item)
    print("Less than or equal to average:", *result)
 
 
#2
def get_even(nums):
    evens = []
    for item in nums:
        if item % 2 == 0:
            evens.append(item)
    return evens
 
 
def get_odd(nums):
    odds = []
    for item in nums:
        if item % 2 != 0:
            odds.append(item)
    return odds
 
 
def task_2():
    n = int(input("2) n = "))
    numbers = []
    for i in range(n):
        numbers.append(random.randint(0, 100))
 
    evens = get_even(numbers)
    odds = get_odd(numbers)
 
    print("Random array:", *numbers)
    print("Even numbers:", evens, "Length:", len(evens))
    print("Odd numbers:", odds, "Length:", len(odds))
 
 
#3
def replace_negative(nums):
    for i in range(len(nums)):
        if nums[i] < 0:
            nums[i] = 0
    print("Updated:", *nums)
 
 
def task_3():
    n = int(input("3) n = "))
    numbers = []
    for i in range(n):
        numbers.append(random.randint(-100, 100))
 
    print("Values:", *numbers)
    replace_negative(numbers)
 
 
#4
def get_max(nums):
    maximum = nums[0]
    for item in nums:
        if item > maximum:
            maximum = item
    return maximum
 
 
def get_min(nums):
    minimum = nums[0]
    for item in nums:
        if item < minimum:
            minimum = item
    return minimum
 
 
def task_4():
    n = int(input("4) n = "))
    numbers = []
    for i in range(n):
        numbers.append(random.randint(0, 100))
 
    print("Values:", *numbers)
    print("Minimum:", get_min(numbers))
    print("Maximum:", get_max(numbers))
 
 
#5
def is_sorted(nums):
    for i in range(len(nums) - 1):
        if nums[i] > nums[i + 1]:
            return False
    return True
 
 
def task_5():
    n = int(input("5) n = "))
    numbers = list(map(int, input().split()))
 
    if is_sorted(numbers):
        print("The array is sorted")
    else:
        print("The array is not sorted")
 
 
task_1()
 