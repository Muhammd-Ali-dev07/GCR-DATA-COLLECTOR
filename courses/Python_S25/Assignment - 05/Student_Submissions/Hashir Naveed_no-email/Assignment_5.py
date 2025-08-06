import os
os.system("cls")


# Task 1: List Sum Calculator

# def sumlist(mylist):
#     total=0
#     for i in range(len(mylist)):
#         total+=mylist[i]
#     return total
# mylist = [5, 10, 15, 20, 25]
# result=sumlist(mylist)
# print(f"The sum of the list is:{result}")

# Task 2: Find Maximum in List

# def findMax(mylist):
#     if (len(mylist))==0:
#         return None
#     max_value=mylist[0]
#     for i in range(1 ,len(mylist)):
#         if mylist[i]>max_value:
#             max_value=mylist[i]
#     return max_value
# mylist = [23, 67, 12, 89, 45, 3]
# maximum=findMax(mylist)
# if maximum is not None:
#     print("The maximum value in the list is:", maximum)
# else:
#     print("The list is empty.")

# Task 3: Count Even Numbers

# def countEven(mylist):
#     evenlist=[]
#     for i in range (len(mylist)):
#         if mylist[i]%2==0:
#             evenlist.append(mylist[i])
#     return evenlist , len(evenlist)
# mylist = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
# even_numbers, total_even = countEven(mylist)
# print("Even numbers found:", even_numbers)
# print("Total even numbers:", total_even)

# Task 4: List Reverser

# def reverseList(mylist):
#     reversed_list = []
#     i= -1
#     while i>= -len(mylist):
#         reversed_list.append(mylist[i])
#         index -= 1
#     return reversed_list
# mylist = [10, 20, 30, 40, 50]
# result=reverseList(mylist)
# print(f"Original list: {mylist}")
# print(f"Reversed list: {result}")


# Task 5: Prime Number Finder (Using Lists)

# def isPrime(N):
#     if N <= 1:
#         return False
#     count = 0
#     i = 1
#     while i <= N:
#         if N % i == 0:
#             count += 1
#         i += 1
#     return count == 2

# def findAllPrimes(mylist):
#     primelist=[]
#     for i in range (len(mylist)):
#         if isPrime(mylist[i]):
#             primelist.append(mylist[i])
#     return primelist , len(primelist)
# mylist = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
# prime_numbers, total_prime =  findAllPrimes(mylist)
# print("Prime numbers found:", prime_numbers)
# print("Total prime numbers:", total_prime)

# Task 6: List Average Calculator

# def calculateAverage(mylist):
#     average=sum(mylist)/len(mylist)
#     return average
# mylist = [80, 90, 85, 88, 92]
# AverageCalculator=calculateAverage(mylist)
# float(AverageCalculator)
# print(f"Numbers: {mylist}")
# print(f"Average: {AverageCalculator}")

# Task 7: List Statistics

# def listStats(mylist):
#     def findMin(mylist):
#         min_value = mylist[0]
#         for i in range(1, len(mylist)):
#             if mylist[i] < min_value:
#                 min_value = mylist[i]
#         return min_value

#     min_val = findMin(mylist)
#     print(f"Minimum: {min_val}")

#     def findMax(mylist):
#         max_value = mylist[0]
#         for i in range(1, len(mylist)):
#             if mylist[i] > max_value:
#                 max_value = mylist[i]
#         return max_value

#     max_val = findMax(mylist)
#     print(f"Maximum: {max_val}")

#     def countPositive(mylist):
#         count = 0
#         for i in range(len(mylist)):  
#             if mylist[i] > 0:
#                 count += 1
#         return count

#     positive = countPositive(mylist)
#     print(f"Positive numbers: {positive}")

#     def countNegative(mylist):
#         count = 0
#         for i in range(len(mylist)):  
#             if mylist[i] < 0:
#                 count += 1
#         return count

#     negative = countNegative(mylist)
#     print(f"Negative numbers: {negative}")

#     def countZero(mylist):
#         count = 0
#         for i in range(len(mylist)):
#             if mylist[i] == 0:
#                 count += 1
#         return count

#     zero = countZero(mylist)
#     print(f"Zero count: {zero}")

# mylist = [-5, 10, -3, 0, 8, -1, 15]
# print(f"List Statistics for:\n{mylist}")
# listStats(mylist)

# Task 8: Perfect Number Finder

# def isPerfect(N):
#     if N<=0:
#         return False
#     sum_of_divisors=0
#     i=1
#     while i<N:
#         if N%i==0:
#             sum_of_divisors+=i
#         i+=1
#     return sum_of_divisors == N
# def findPerfectNumbers(mylist):
#     Perfect_Number=[]
#     for i in range(len(mylist)):
#         if isPerfect(mylist[i]):
#             Perfect_Number.append(mylist[i])
#     return Perfect_Number
# mylist=[6, 28, 496, 10, 12]
# result=findPerfectNumbers(mylist)
# print(f"Perfect numbers in the list: {result}")