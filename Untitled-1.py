# plant = "Spathiphyllum"

# # Take a string as input from the user

# user_input = input("Enter a plant name: ")

# # Check the conditions using conditional execution

# if user_input == "Spathiphyllum":
#     print("Yes - Spathiphyllum is the best plant ever!")
# elif user_input == "spathiphyllum":
#     print("No, I want a big Spathiphyllum!")
# else:
#     print("Spathiphyllum! Not {user_input}!")




# numbers = [1, 2, 3, 4, 5]
# print("orignal list contents:", numbers) 
# print(len(numbers))


# del numbers [-1]
# print(numbers)
# print(len(numbers))


# hat_list = [1, 2, 3, 4, 5]

# var = int(input("enter an integer to replace the middle element:"))
# hat_list[int(len(hat_list)//2)] = var
# print(hat_list)



'''Write a program to print the first 10 natural numbers using a while loop. Each number 
 should be printed on a new line'''

# i = 1
# while i <= 100:
#     print(i)
#     i += 1

'''Write a program to display numbers from -10 to -1 using a for loop.'''

# for i in range(-10, 0)
#     print(i)


'''Practice Problem: Write a program to display a message “Done” after the successful execution of a
 for loop that iterates from 0 to 4.'''

# for i in range(5):
#     print(i)
# else:
#     print("done")


'''Practice Problem: Write a program that accepts a number from the user and calculates the sum of all
 numbers from 1 up to that number.'''

# n = int(input("enter a number: "))
# sum = 0
# for i in range(1, n+1):
#     sum += i
# print("sum is :", sum)


'''Practice Problem: Create a program that takes an integer and prints its multiplication table from 1 to 10'''

# num = int(input("enter a number: "))
# for i in range(1, 11):
#     product = num * i
#     print(product)


'''Practice Problem: Write a program that takes an integer n and prints the cube of every number from 1 to n'''

# n = int(input("enter a number:"))
# print("cube of input is;", {n ** 3})


"""Practice Problem: Given a list of numbers, iterate through it and print numbers that satisfy these conditions:

The number must be divisible by five.
If the number is greater than 150, skip it and move to the next.
If the number is greater than 500, stop the loop entirely."""

# numbers = [12, 75, 150, 180, 145, 525, 50]
# for element in numbers:
#     if element >500:
#         break
#     if element > 150:
#         continue 
#     elif element % 5 == 0:
#         print(element)


# for counter in range(2, 8):
#     print("the value of counter is currently:", counter)

# for counter in range(2, 8, 3):
#     print("the value of counter is currently:", counter)

# for counter in range(2, 1):
#     print("the value of counter is currently:", counter)

# power = 1
# for expo in range(16):
#     print("2 raised to the power of", expo, "is", power)
#     power *= 2


# power = 1
# for expo in range(16):
#     print("2 raised to the power of", expo, "is", power)
#     power *= 2
#     if expo == 7:
#         break


# power = 1
# for expo in range(16):
#     if expo == 7:
#         continue
#     print("2 raised to the power of", expo, "is", power)
#     power *= 2


# largest_counter = -999999999
# counter = 0

# while True:
#     number = int(input("enter a number or -1 to end the program:"))
#     if number == -1:
#         break
#     counter += 1
#     if number > largest_number:
#         largest_number = number 

# if counter != 0:
#     print("the largest number is:", largest_number)
# else:
#     print("you haven't entered any number.")


'''Practice Problem: Given a list of numbers, use a loop to count how many times a specific number (e.g., 10) appears.
Given Input:
list1 = [10, 20, 10, 30, 10, 40, 50]
target = 10'''

# number=[10, 20, 30, 10, 50, 10, 60, 70, 10, 10]
# target = 10
# counter = 0
# for element in number:
#     if element == target:
#         counter += 1
# print(f" the target is {target}: no. of repeated times {counter}")


# list1 = [10, 20, 10, 30, 10, 40, 50]
# target = 10
# count = 0
# for element in list1:
#     if element == target:
#         count += 1
# print(f" the target is {target}: no. of repeated times {count}")


'''Practice Problem: Given a Python list, use a loop to print only the elements that are located at
 odd index positions (index 1, 3, 5, etc.).

 Given Input: my_list = [10, 20, 30, 40, 50, 60, 70, 80, 90, 100]'''

# list = [10, 20, 30, 40, 50, 60, 70, 80, 90, 100]
# for odd_index in range(1, len(list), 2):
#     print(list[odd_index])
    