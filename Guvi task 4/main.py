
# Question 1
# Given numbers list in the question
numbers_given = [10, 501, 22, 37, 100, 999, 87, 351]

# Creating a empty list to store the odd or even numbers
even_numbers = []
odd_numbers = []

# Loop condition to go through each number in the list
for num in numbers_given:

    # Checking if number is divisible by 2
    if num % 2 == 0:
        # If remainder is 0 → Even number
        even_numbers.append(num)
    else:
        # Otherwise → Odd number
        odd_numbers.append(num)

# Printing the results
print("Even Numbers List:", even_numbers)
print("Odd Numbers List:", odd_numbers)

#Question 2

# Given numbers list in the question
numbers = [10, 501, 22, 37, 100, 999, 87, 351]

# Creating a empty list to store the prime numbers
prime_list = []

# Checking each number in the list
for x in numbers:

    # Prime numbers must be greater than 1
    if x > 1:
        is_prime = True  # assume number is prime

        # check if number is divisible by any number from 2 to num-1
        for y in range(2, x):
            if x % y == 0:
                is_prime = False  # not prime
                break  # stop checking further

        # if still true → it is prime
        if is_prime:
            prime_list.append(x)

# Count how many primes numbers found
count = len(prime_list)

# Print result
print("Prime numbers:", prime_list)
print("Total prime numbers:", count)

# Question 3

# Given numbers list in the question
numbers = [10, 501, 22, 37, 100, 999, 87, 351]

# Creating a empty list for storing happy numbers
happy_numbers = []


# Creating Function to check if a number is Happy number
def is_happy(n):
    seen = set()  # to store numbers we already checked

    while n != 1 and n not in seen:
        seen.add(n)

        total = 0


        for digit in str(n):
            total += int(digit) ** 2

        n = total

    return n == 1  # true if happy


# Check each number in list to check if it is happy
for i in numbers:
    if is_happy(i):
        happy_numbers.append(i)

# Counting the happy numbers
count = len(happy_numbers)

# Print results
print("The Happy Numbers are:", happy_numbers)
print("Total Happy Numbers:", count)

# Question 4

# Take input from user
number = int(input("Enter a number: "))


# Finding last digit of the input number
last_digit = number % 10

# Finding first digit of the input number
while number >= 10:
    number = number // 10   # remove last digit step by step

first_digit = number

# Finding the sum
sum_digits = first_digit + last_digit

# Display result
print("Sum of first and last digit:", sum_digits)

 # Question 5

# to store number of ways
count = 0

# trying all the possibilities to get the count
for one in range(11):        # 1₹ coins
    for two in range(6):     # 2₹ coins
        for five in range(3): # 5₹ coins
            for ten in range(2): # 10₹ coins

                # check total value
                total = one*1 + two*2 + five*5 + ten*10

                if total == 10:
                    print("1₹:", one, "2₹:", two, "5₹:", five, "10₹:", ten)
                    count = count + 1

# print total ways
print("Total ways =", count)

#Question - 6

# Creating own python list
lista = ["BMW", "Audi", "Tesla", "Toyota"]
listb = ["Honda", "BMW", "Tesla", "Ford"]
listc = ["Tesla", "Kia", "BMW", "Hyundai"]

# Creating a empty list to store duplicates
duplicate_elements = []

# Check each item in first list
for i in lista:
# if a car is present in all three lists
    if i in listb and i in listc:
        duplicate_elements.append(i)

# Printing the result
print("Duplicate cars in all three lists:", duplicate_elements)

#Question - 7

# Creating the python list
numbers = [4,5,1,2,0,4,5,2,9,0,0,9,7,6,5,4,2,1,0,0]

# Creating a empty variable to store the answer
Non_repeating_number = None

# Loop condition to find first repeating numbers
for i in numbers:

    # count how many times number appears
    if numbers.count(i) == 1:
        Non_repeating_number = i
        break  # to stop when the first non-repeating number is found

# Printing the result
if Non_repeating_number is not None:
    print("First non-repeating numbers is:", Non_repeating_number)
else:
    print("No non-repeating numbers found")

# Question- 8

# Creating a rated and sorted list

sorted_list = [3,7,12,18,25,30,35,90,101,909,1000]
unsorted_list = [18,5,27,2,14,90,1,87,65]

# In a sorted list, first element is the minimum
min_sorted = sorted_list[0]
min_unsorted = unsorted_list[0]
# in unsorted list Check all elements one by one
for num in unsorted_list:
    if num < min_unsorted:
        min_unsorted = num
# Printing the results
print("Sorted List:", sorted_list)
print("Minimum element in sorted list:", min_sorted)
print("\nUnsorted List:", unsorted_list)
print("Minimum element in unsorted list:", min_unsorted)