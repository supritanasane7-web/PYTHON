# print("hello world") 
# age = 20
# print("my age is", age)

# age = "twenty"
# print("my age is", age)
# print(type (age))

# name = "Alice"
# profession = "engineer"
# experience = 5
# print("hello, I am", name, "I am a", profession, "with", experience, "years of experience.")

# x=5
# print(x,type(x))
# x= "hello world"
# print(x,type(x))
# x=20
# print(x,type(x))
# x=20.5
# print(x,type(x))
# x=1j
# print(x,type(x))
# x=("apple", "banana", "cherry")
# print(x,type(x))
# x=("apple", "banana", "cherry")
# print(x,type(x))
# x=range(6)
# print(x,type(x))
# x={"name" : "jhon", "age" : 30,}
# print(x,type(x))
# x={"apple", "banana", "cherry"}
# print(x,type(x))
# x=frozenset({"apple", "banana", "cherry"})
# print(x,type(x))
# x= True
# print(x,type(x))
# x= b"hello"
# print(x,type(x))
# x=bytearray(5)
# print(x,type(x))
# x=memoryview(bytes(5))
# print(x,type(x))
# x= None
# print(x,type(x))


#                         ##operators

# print("40 + 2 =", 40 + 2)
# print("40 - 2 =", 40 - 2)
# print("40 * 2 =", 40 * 2)
# print("40 / 2 =", 40 / 2)
# print("40 % 2 =", 40 % 2)
# print("40 // 2 =", 40 // 2)
# print("40 ** 2 =", 40 ** 2)

# '''
#    x    y    x&y
#    0    0     0
#    0    1     0
#    1    0     0
#    1    1     1

# 0010 1010 => 5
# 1100 1101 => 2
# -------
# 0000 1000 => 8

# '''

# x=(5 & 6)
# print(x)
 
# x = 5
# print(x)

# x +=3
# print(x)

# x -=2
# print(x)

# x *=3
# print(x)

# x /=2
# print(x)

# x //=3
# print(x)

# x *=5 
# print(x)

# x **=2
# print(x)

# x = 5
# x %=2
# print(x)
 
# x |= 3
# print(x)

# x ^= 3
# print(x)

          ### Comparison operators ###

# a = 10
# b = 20

# print("a == b; ", a == b)
# print("a == 10;", a == 10)

# print("a != b;", a != b)
# print("a != 10;", a != 10)

# print("a > b;", a > b)
# print("a < b:", a < b)

# print("a <= b:", a <= b)
# print("a >= b:", a >= b)
# print("a >= 10:", a >= 10)


                        ### Logical operators ### 

# x = 5
 
# print(x < 5 and x < 10)
# print(x < 5 or x < 4)
# print(not (x < 5 and x < 10))

# x = 2
 
# print(x < 5 and x < 10)
# print(x < 5 or x < 4)
# print(not (x < 5 and x < 10))

# x = 3
 
# print(x < 5 and x < 10)
# print(x < 5 or x < 4)
# print(not (x < 5 and x < 10))

# y = 3                             ### this is primetive data type and hold same address ###
# print(x is y)
# print(x is not y)

# 

                                ### binery operators ###

# x = 10      #   0000 1010
# y = 20      #   0001 0100

# print (x & y) #0
# print (x | y) #30        
# print (x ^ y) #30            ( ZORO OPRATER )
# print (~x)                  # (xor oprater)
# print (~y)
# print (x << 2)              # 0000 1010 => 0001 0100 ( forverd shift )
# print (y << 2)
# print (x >> 2)              # 0000 1010 => 0000 0010 (backward shift)
# print (y >> 2)

# ''' 
# 0000 1010
# 0001 0100
# ----------
# 0001 1110

# '''

                    ### python keywords ###
# are used for defining the syntax and structure of the Python language. They are reserved words that cannot be used as identifiers (such as variable names, function names, etc.) in Python. 

        ### input and output function ###

# name = input ("please enter your name: ")
# print ("hello", name)
# age = input ("please enter your age: ")
# print (" you are ", age , "years old") 
# phone = input ("please enter your phone number: ")
# print ("contact number is ", phone)
# email = input ("please enter your email: ")
# print ("email is ", email)


# x = input ("enter first value for sum:")    #### this not work becouse of string concatenation ###
# y  = input ("enter second value for sum:")
# z = (x) + (y)
# print ("sum:", z)


# x = input ("enter first value for sum:")     #### use int and convet it and ^its start doing work ####-
# y  = input ("enter second value for sum:")      ### type casting is process is use to chaange the data type of a value to another data type ###
# z = int(x) + int(y)
# print ("sum:", z)


### write a program to calculate the hypotenuse between to side 

### formula is hypotenuse  = H^2 = p^2 + B^2

# B = input ("the base of traingle is ;")
# P = input ("the perpendicular of traingle is ;")
# H = ((int(B) ** 2) + (int(P) ** 2)) ** (1/2)
# print (H)
 
### write a program to print this patten using just print function 

# print ("+------------------+")                       ### this is static patten to write a code ###
# print ("|                  |") 
# print ("|                  |") 
# print ("|                  |") 
# print ("|                  |") 
# print ("|                  |") 
# print ("+------------------+")


# print (("+") + "-"*10 + "+")                            ### this is dynamic approch for the codding ###
# print (("|" + " "*10  + "|\n") * 5, end="")             ### /n is use to print is the next line ###
# print (("+") + "-"*10 + "+")                            ### end use to end the line and not print the next line ###


### string manipulation ### 

# from numpy import number


# city = "bhopal"
#     012345
#    -6 -5 -4 -3 -2 -1

# print (city [0])                # B (frst character)   
# print (city [-6])
# print (city [2])                # O (third caracter)
# print (city [-1])               # L (last caracter)
# print (city [-1])             
# print (city [-3])

# print (2==2)          ### campariton opprater ### 
# print(2==2.0)
# print(2==2.1)

# var = 0 # assigning 0 to var 
# print (var==0)

# var = 1 # assigning 1 to var 
# print (var==0)


 ### conditional opprater by using if ###

# var = 11

# if var == 11:
#      print ("var is 11")
# print ("hello")


# var = 11

# if var == 1:
#     print ("var is 11")
# print ("hello")


                                ### if & else function ###

# number1 = int (input("enter the frist number:"))
# number2 = int (input("enter the second number:"))
 
# if number1 > number2:
#     large_number = number1
# else:
#     large_number = number2

# if number1 > number2: large_number = number1 
# else: large_number = number2

# print ("the large number is:", large_number)

# number1 = int (input("enter the frist number:"))
# number2 = int (input("enter the second number:"))
# number3 = int (input("enter the third number:"))

# largest_number = number1 

# if number2 > largest_number:
#     largest_number = number2

# if number3 > largest_number:
#     largest_number = number3 

# largest_number = max(number1, number2, number3)
# lowest_number = min(number1, number2, number3,)

# print ("the large number is:", largest_number)
# print ("the lowest number is:", lowest_number)


                ### LOOPS function ###

### while loop ###

# while True:
#     print ("i am stuck in a loop.")
    
# largest_number = -99999

# number = int (input("enter a number or type -1 tp stop:"))

# while number != -1:
#         if number > largest_number:
#                 largest_number = number
#         number = int(input("enter a  numbr or type -1 to stop:"))

# print ("the largest numbr is:", largest_number)

# num = int (input("enter a number:"))
# even_count = 0
# odd_count = 0
# while num != 0:
#         if num % 2 == 0:
#                 even_count += 1
#         else:
#                 odd_count += 1

#         num = int (input("enter a number:"))

# print("even:", even_count)
# print("odd:", odd_count)


# counter = 5
# while counter !=0:
#         print("inside the loop.", counter)
#         counter -=1
# print("outside the loop.", counter)

# counter = 5
# while counter:
#         print("inside the loop.", counter)
#         counter -=1
# print("outside the loop.", counter)


                                ### for loop ###


# for counter in range(10):
#         print("inside the loop.", counter)


# for counter in range(2, 8):
#         print("counter:", counter)


                                        ### break and continue statement ### 

# print("the break instruction:")
# for counter in range(1,6):
#         if counter == 3:
#                 break
#         print("inside the loop.", counter)
# print ("outside the loop.")


# print("the break instruction:")
# for counter in range(1,6):
#         if counter == 3:
#                 continue
#         print("inside the loop.", counter)
# print ("outside the loop.")


# largest_number = -99999
# counter = 0 

# while True:
#         number = int(input("enter a number or type -1 to stop:"))
#         if number == -1:
#                 break 
#         counter += 1
#         if number > largest_number:
#                 largest_number = number 

# if counter !=0:
#         print("the largest number is:", largest_number)
# else:
#         print("you haven't entered any number.")


# largest_number = -99999
# counter = 0
# number = int(input("enter a number or type -1 to stop:"))
# while number != -1:
#         if number == -1:
#                 continue 
#         counter += 1
        
#         if number > largest_number:
#                 largest_number = number 
#         number = int(input("enter a number or type -1 to stop:"))

# if counter:
#         print("the largest number is:", largest_number)
# else:
#         print("you haven't entered any number.")
        
# counter = 0
# while counter < 5:
#         print(counter)
#         counter += 6
# else: 
#         print("else:", counter)


                ### commands for the gtihub ### 

# git add *
# git commit -m "explain the commit here"
# git push 


                        ### logical expression ### 



                        ### LIST ###

'''in list i=we use indexing from 0 becouse element hold the address  of the index element and use variable asa a refrance
the element'''

# a list is a data set of pythone #

# numbers = []   # declaration
# numbers = [10, 5 , 7 , 2 ,1] # declaration and initialisation 
 
# print (numbers)
# print(type(numbers))

# print(numbers[0])
# print(numbers[1])
# print(numbers[2])
# print(numbers[3])
# print(numbers[4])

# numbers[0] = 100  # watting for element 
# print(numbers)

# numbers = [ 10, 5, 7, 6, 1]
# print("orignal list contentes:", numbers) # print orignal list contents
# numbers[0] = 111
# print("new list contents:", numbers) # current list contents 

# print("orignal list contents:", numbers) #printing orignal list contents
# numbers[1] = numbers[4] # copying value of the fifth element to the contents 
# print("new list contents:", numbers) # printing current list contents 

#                         ### LEN function ### use to difine the length of the list in a ststic or dynamic way 

# print(numbers)
# print(len(numbers))

#                         ### DEL keyword ### use to delete the list and the any elements of list and code 

# del numbers [1]
# print(numbers)
# print(len(numbers))

#                         ### negative indix is legal and very usefull ### 
#                         # the last element is the frist element in this neg-indix 

# numbers = [111, 7, 5, 1]
# print(numbers[-1])

# print(numbers[-2])
# print(numbers[-4])
# #print(numbers[-5])

# print(numbers[len(numbers) * -1])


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



                                ### method of LIST ###

### append ### use to add element in the last of the list and also increase the length of the list by 1 ###

# list = [5, 6, 3, 4, 7,]
# print(list)
# print(f'length of list:{len(list)}')
# list.append(2)
# print(list)
# print(f'length of list:{len(list)}')
# print(f'who are you{list}')


### insert ###

# number = [ 111, 7, 8, 1]
# print(len(number))
# print(number)

# number.append(4)

# print(len(number))
# print(number)

# number.insert(0, 222)
# print(len(number))
# print(number)
 

# my_list = [1, 2, 3, 4, 5, 6, 7]
# for count in range(len(my_list)):  
#         print(my_list[count])



# my_list=[]
# for count in range(1, 11):
#     my_list.append(count)
# print(my_list)


# my_list=[]
# for count in range(1, 11):
#     my_list.insert(count, count)
# print(my_list)


### we can also do this while loop ###

# my_list = []
# count = 1
# while count<=10:
#     my_list.append(count)
#     count += 1
# print(my_list)



# my_list = [10, 20, 30, 40, 50, 60, 70, 80, 90, 100]
# for count in range(10):
#     my_list[count] += 1
# print(my_list)

# git add *
# git commit -m "explain the commit here"
# git puch


            ### sorting ###

### bubble sorting ###


# my_list = [8, 10, 6, 2, 4]
# print(my_list)
# for index1 in range(len(my_list)-1):
#     for index in range(len(my_list)-1):
#         if(my_list[index] > my_list[index + 1]):
#             my_list[index], my_list[index + 1] = my_list[index + 1], my_list[index]
# print(my_list)


            ### efishint way of sorting ###

# my_list = [8, 10, 6, 2, 4]
# print(my_list)
# count = 0
# for index1 in range(len(my_list)-1):
#     for index in range(len(my_list)-1 - index1):
#         count +=1
#         if(my_list[index] > my_list[index + 1]):
#             my_list[index], my_list[index + 1] = my_list[index + 1], my_list[index]
# print(my_list)
# print ("run time:", count, "times")

'''
4 => 5th element sorted
3 => 4th element sorted
2 => 3th element sorted
1 => 2th element sorted
'''
### we can also incress the number of element in the list for sorting ###

# my_list = [8, 10, 6, 2, 4]
# swapped = True   # its a little fake, we need it to enter the while loop
# count = 0
# while swapped:
#     swapped = False 
#     for i in range(len(my_list) -1):
#         count +=1
#         if my_list [i] > my_list[i + 1]:
#             swapped = True # swap occurred 
#             my_list[i], my_list[i + 1] = my_list[i + 1], my_list[i]
# print(my_list)
# print("loop are running for:", count, "times")


                
                   ### most efishint way of sorting ###

# my_list = [1, 2, 3, 4, 5]
# swapped = 0
# print(my_list)
# count = 0
# for index1 in range(len(my_list)-1):
#     for index in range(len(my_list)-1 - index1):
#         count +=1
#         if(my_list[index] > my_list[index + 1]):
#             my_list[index], my_list[index + 1] = my_list[index + 1], my_list[index]
#             swapped = 1
#     if swapped == 0:
#         break

# print(my_list)
# print ("run time:", count, "times")


                ### most easy way for sorting ###

# my_list = [8, 10, 6, 2, 4]
# my_list.sort()
# print(my_list)


                ### REVERS THE SORTING ###


# list = [5, 3, 1, 2, 4]
# print(list)
# list.reverse()
# print(list)


'''
length = x 
[ a, b, c, d, e, f, g]
[ g, f, e, d, c, b, a]

0 -- 1
1 -- 2
-1 * (index +1)

[a, b, c, d, e, f, g, h, i, j]
loop = 5
a = j
a =>0 
j => 9 or -1
'''
###print(len(list)//2) [FORMULA]###

# list = [8, 10, 6, 2, 4]
# print(list)
# for index in range(len(list)//2):
#     #print(lest(index))
#     list[index], list[(-1 * (index + 1))] = list[(-1 * (index + 1))], list[index]
# print(list)

# my_list = [10, 5, 6, 2, 1]
# del my_list
# print(my_list)


            ### use of in and not ###

# my_list = [10, 5, 6, 12, 1]
# print(5 in my_list)
# print(5 not in my_list)
# print(12 in my_list)

            ### qustion = find largest no. ###
# my_list = [17, 3, 11, 5, 1, 9, 7, 15, 13]
# largest = 0

# for index in range(len(my_list)):
#     if largest < my_list[index]:
#         largest = my_list[index]
# print(largest)


            ### secound approch for this qustion ###

# my_list = [17, 3, 11, 5, 1, 9, 7, 15, 13]
# largest = my_list[0]

# for element in my_list:
#     if largest < element:
#         largest = element
# print(largest)


            ### qustion = find 5 in list and its index ###

# my_list = [17, 3, 11, 5, 1, 9, 7, 15, 13]

# for index in range(len(my_list)):
#     if my_list[index] == 5:
#         print("5 is founf at:", index)
#         break




# a = 20
# b = 30
# # print(a < b and a == 20)
# print(a > b and a == 20)

# print(a < b or a == 20)
# print(a > b or a == 20)

# print(not(a < b and a == 20))
# print(not(a > b and a == 20))

# print(a is b)
# print(a is not b)


                        ### replace ###

# print ("text".replace('python','AI'))

                        ### split and join ###

# csv = 'rahul,22,bhopal,engineer'
# parts = csv.split(',')
# print("parts:",parts)
# print(parts[0])
# rejoined = ' | '.join(parts)
# print("Rejoined:", rejoined)


                        ### cheak content ###

# print('hello123'.isalnum())
# print('hello123*'.isalpha())
# print('12345'.isdigit())
# print('python'.isalpha())
# print(' '.isspace())



                                ### start/end cheak ###

# email = 'student@gamil.com'
# #a@b.c
# print(email.endswith('.com'))


# a =10
# print ("var a:", a)
# print("address of var a in integer:" id (a))
# print("address of var a in hex:", hex(id(a)))

# print(hex(id(number)))
# print(hex(id(number[0])))
# print(hex(id(number[1])))
# print(hex(id(number[2])))



# list = [5, 4, 6, 3, 8]
# print(len(list))
# print(list)

# list.append(7)
# print(len(list))
# print(list)
 
# list.insert(0, 222)
# print(len(list))
# print(list)
 

# list = [1, 2, 3, 4, 5, 6, 7, 8, 90, 10]
# print(len(list))
# for index in range(len(list)):
#     print(list[index])


# index = 0
# while index < len(list):
#     print(list[index])
#     index += 1

# list = []
# for count in range (0, 10):
#     list.insert(count, count)
# print(list)


# list = []
# for count in range (0, 10):
#     list.append(count + 1)
# print(list)

# my_list = [10, 20, 30, 40, 50, 60, 70, 80, 90, 100]
# for count in range(len(my_list)):
#     my_list[count]+=1
# print(my_list)


# my_list = [10, 20, 30, 40, 50, 60, 70, 80, 90, 100]
# sum =0
# for count in range(len(my_list)):
#     sum += my_list[count]
# print(sum)



# my_list = [10, 20, 30, 40, 50, 60, 70, 80, 90, 100]
# index = 0
# for abc in my_list:
#     print("my_list[",index, "] => ",abc)

#     index += 1


# a = 10
# b = 20

# print("a:", a)
# print("b:", b)

# print("---------------")


# # b = a
# # a = b

# # temp = b
# # b = a
# # a = temp

# a, b = b, a

# print("a:", a)
# print("b:", b)


# my_list = [10, 20, 30, 40, 50, 60, 70, 80, 90, 100]

# print("my_list")
# # swap - 2nd and 5th values

# my_list[1], my_list[4], = my_list[4], my_list[1]
# print(my_list)

# list = [10, 20, 30, 40, 50, 60, 70, 80, 90, 100]
# list.reverse()
# print(list)

# list = ["D", "F", "S", "A", "Z"]
# list.sort()
# print(list)

# list = [10, 20, 30, 40, 50, 60, 70, 80, 90, 100]
# new_list = list[-1:1]
# print(new_list)


# list = [0, 5, 6, 3, 7]
# print(2 in list)
# print(2 not in list)
# print(5 in list)


'''list = [17, 3, 11, 5, 1, 9, 7, 15, 13]

list =  [17, 3, 11, 5, 1, 9, 7, 15, 13] to find 5'''


                        ### list comprehension ### 

# row = []
# for i in range (8):
#     row.append("white_pawn")
# print(row)




# row = ["white_pawn" for i in range(8)]
# print(row)


# squares = [ x ** 2 for x in range(10)]
# print(squares)


# # twos = [2 ** i for i in range(8)]
# # print(twos)

# [0, 1, 4, 9, 16, 25, 36, 49, 64, 81]
# odds = [x for x in squares if x % 2 != 0]
# print(odds)


boards = []
for i in range(8):
    row = ["EMPTY" for i in range (8)]
    boards.append(row)
print(boards)

                                                