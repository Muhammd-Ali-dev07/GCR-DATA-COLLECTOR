# Task 1:

# Method 1: Using a temporary variable 

# a=25
# b=40
# print("Before Swapping: ")
# print("a: ",a,", b: ",b)
# temp=a
# a=b
# b=temp
# print("After Swapping: ")
# print("a: ",a,", b: ",b)

# Method 2: Without using any extra variable (A, B = B, A)

# a=25
# b=40
# print("Before Swapping: ")
# print("a: ",a,", b: ",b)
# a, b = b, a
# print("After Swapping: ")
# print("a: ",a,", b: ",b)

# Task 2:

# • Method 1:

# N1=int(input("N1: "))
# N2=int(input("N2: "))
# N3=int(input("N3: "))
# N4=int(input("N4: "))
# N5=int(input("N5: "))
# if N1>=N2 and N1>=N3 and N1>=N4 and N1>=N5:
#    print("The maximum number is: ",N1) 
# if N2>=N1 and N2>=N3 and N2>=N4 and N2>=N5:
#    print("The maximum number is: ",N2) 
# if N3>=N1 and N3>=N2 and N3>=N4 and N1>=N5:
#    print("The maximum number is: ",N3) 
# if N4>=N1 and N4>=N2 and N4>=N3 and N4>=N5:
#    print("The maximum number is: ",N4) 
# if N5>=N1 and N5>=N2 and N5>=N3 and N5>=N4:
#    print("The maximum number is: ",N5) 
# if N1<=N2 and N1<=N3 and N1<=N4 and N1<=N5:
#    print("The minimum number is: ",N1) 
# if N2<=N1 and N2<=N3 and N2<=N4 and N2<=N5:
#    print("The minimum number is: ",N2) 
# if N3>=N1 and N3<=N2 and N3<=N4 and N1<=N5:
#    print("The minimum number is: ",N3) 
# if N4<=N1 and N4<=N2 and N4<=N3 and N4<=N5:
#    print("The minimum number is: ",N4) 
# if N5<=N1 and N5<=N2 and N5<=N3 and N5<=N4:
#    print("The minimum number is: ",N5) 

# • Method 2:

# N1=int(input("N1: "))
# N2=int(input("N2: "))
# N3=int(input("N3: "))
# N4=int(input("N4: "))
# N5=int(input("N5: "))
# if N1>=N2 and N1>=N3 and N1>=N4 and N1>=N5:
#    print("The maximum number is: ",N1) 
# elif N2>=N1 and N2>=N3 and N2>=N4 and N2>=N5:
#    print("The maximum number is: ",N2) 
# elif N3>=N1 and N3>=N2 and N3>=N4 and N1>=N5:
#    print("The maximum number is: ",N3) 
# elif N4>=N1 and N4>=N2 and N4>=N3 and N4>=N5:
#    print("The maximum number is: ",N4) 
# elif N5>=N1 and N5>=N2 and N5>=N3 and N5>=N4:
#    print("The maximum number is: ",N5) 
# if N1<=N2 and N1<=N3 and N1<=N4 and N1<=N5:
#    print("The minimum number is: ",N1) 
# elif N2<=N1 and N2<=N3 and N2<=N4 and N2<=N5:
#    print("The minimum number is: ",N2) 
# elif N3>=N1 and N3<=N2 and N3<=N4 and N1<=N5:
#    print("The minimum number is: ",N3) 
# elif N4<=N1 and N4<=N2 and N4<=N3 and N4<=N5:
#    print("The minimum number is: ",N4) 
# elif N5<=N1 and N5<=N2 and N5<=N3 and N5<=N4:
#    print("The minimum number is: ",N5)
 
# • Method 3:

# N1=int(input("N1: "))
# N2=int(input("N2: "))
# N3=int(input("N3: "))
# N4=int(input("N4: "))
# N5=int(input("N5: "))
# max=N1
# min=N1

# if N2>=max:
#    max=N2
# if N3>=max:
#    max=N3
# if N4>=max:
#    max=N4
# if N5>=max:
#    max=N5

# if N2<=min:
#    min=N2
# if N3<=min:
#    min=N3
# if N4<=min:
#    min=N4
# if N5<=min:
#    min=N5
# print("The maximum number is: ",max) 
# print("The minimum number is: ",min)

# • Method 4: Using a smart loop approach with only one condition per iteration
    
# count = 1 
# max = -1000000000000000000000000000
# min=-max
# while count<=5:
#     n = int(input(f"N{count}: "))
#     count+=1
#     if max<=n:
#         max = n
#     if min>=n:
#         min = n

# print("The maximum number is: ", max)
# print("The minimum number is: ", min)
        
# Task 3:

# n = int(input("N: "))

# even = 2
# while even <= n:
#     a = 0
#     while a <=rows even:
#         print(even, end=' ')
#         a += 1
#     print()
#     even += 2

# Task 4:

# n = int(input("N: "))
# rows=n
# while rows >= 1:
#     a = rows 
#     while a >= 1:
#         print(a, end=" ")
#         a -= 1  
#     print() 
#     rows -= 1  

# Task 5:  

# N = int(input("Enter a number (1-10): "))
# while not (1 <= N <= 10):
#     print("Wrong Input")
#     N = int(input("Enter a number (1-10): "))

# i = 1
# while i<=N:
#     j=1
#     while j <=N:
#         print(f"{i}""x"f"{j}""=" , i*j,end=" ")
#         j+=1
#     print()
#     i+=1

# Task 6:

# n = int(input("N = "))
# rows = 1
# while rows <= n:
#     a=1
#     while a<=rows:
#         print(a,end=" ")
#         a+=2
#     print()
#     rows+=2

# Task 7: 

# marks=int(input("Marks = "))
# while not marks<=100:
#     print("wrong Input")
#     marks=int(input("Marks = "))
# if marks<=100 and marks>=95:
#     print("Marks: ",marks)
#     print("Grade: A+")    
#     print("(Outstanding!)")    
#     print("GPA: 4.O")    
# elif marks<=94 and marks>=90:
#     print("Marks: ",marks)
#     print("Grade: A")    
#     print("(Excellent!)")    
#     print("GPA: 3.7")    
# elif marks<=89 and marks>=85:
#     print("Marks: ",marks)
#     print("Grade: B+ ")    
#     print("(Good job! Keep improving!)")    
#     print("GPA: 3.3")    
# elif marks<=84 and marks>=80:
#     print("Marks: ",marks)
#     print("Grade: B ")    
#     print("(Well done!)")    
#     print("GPA: 3.O")  
# elif marks<=79 and marks>=75:
#      print("Marks: ",marks)
#      print("Grade: C+ ")    
#      print("(Not bad, but you can do better!)")    
#      print("GPA: 2.7")  
# elif marks<=74 and marks>=70:
#      print("Marks: ",marks)
#      print("Grade: C ")    
#      print("(Average performance)")    
#      print("GPA: 2.3") 
# elif marks<=69 and marks>=65:
#      print("Marks: ",marks)
#      print("Grade: D+ ")    
#      print("(Need to work harder)")    
#      print("GPA: 2.O") 
# elif marks<=64 and marks>=60:
#      print("Marks: ",marks)
#      print("Grade: D ")    
#      print("(Below average)")    
#      print("GPA: 1.7") 
# elif marks<=60:
#      print("Marks: ",marks)
#      print("Grade: F ")    
#      print("(Don't give up! Try again!)")    
#      print("GPA: O.O") 
    


