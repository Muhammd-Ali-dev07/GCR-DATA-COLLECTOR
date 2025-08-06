# Task 1: Create Basic Math Functions 

# def Add(A, B):
#     return A+B
# def Multiply(A, B):
#     return A*B
# print("Enter two numbers for addition and multiplication")
# N1=int(input("N1: "))
# N2=int(input("N2: "))
# sum_result=Add(N1,N2)
# sum_multiply=Multiply(N1,N2)
# print(f"{N1} + {N2}= {sum_result}")
# print(f"{N1} * {N2}= {sum_multiply}")

# Task 2: Power Function Implementation

# def Power(A,B):
#     result = 1
#     count = 0
#     while count<B:
#         result=result*A
#         count+=1
#     return result
# N1=int(input("Enter base: "))
# N2=int(input("Enter power: "))
# final_result=Power(N1,N2)
# print(f"{N1}^{N2} = {final_result}")

# Task 3: Composite Number Detector

# def Is_Composite(Number):
#     count=0
#     i=1
#     while i<=Number:
#         if Number % i==0:
#             count+=1
#         i+=1
#         if count>2:
#             return True
#         else:
#             return False
# num = int(input("Enter a number: "))
# if Is_Composite(num):
#     print(f"{num} is a composite number")
# else:
#     print(f"{num} is not a composite number")

# Task 4: Prime Number Checker

# def Is_Prime(Number):
#     count=0
#     i=1
#     while i<=Number:
#         if Number % i==0:
#             count+=1
#         i+=1
#     if count==2:
#         return True
#     else:   
#         return False
# num = int(input("Enter a number: "))
# if Is_Prime(num):
#     print(f"{num} is a prime number")
# else:
#     print(f"{num} is not a prime number")

# Task 5: Find All Prime Numbers in Range

# def Is_Prime(Number):
#     count = 0
#     i = 1
#     while i <= Number:
#         if Number % i == 0:
#             count += 1
#         i += 1
#     if count == 2:
#         return True
#     else:
#         return False

# # Get input from user
# start = int(input("Start = "))
# end = int(input("End = "))
# current = start
# total_count = 0

# print(f"\nPrime numbers between {start} and {end}:")

# while current <= end:
#     if Is_Prime(current):
#         print(current, end=", ")
#         total_count += 1
#     current += 1

# print(f"\nTotal prime numbers found: {total_count}")

# Task 6: DEBUG - Fix the Broken Square Function

# def square(number):
#     result = number * number
#     print(f"The square is:  {result}")
#     return result

# print("SQUARE CALCULATOR")
# num = int(input("Enter a number: "))
# answer = square(num)
# print(f"Final answer: {answer}")

# Task 7: DEBUG - Fix the Grade Calculator

# def grader(marks):
#     if marks > 100:
#         return "Invalid marks! Cannot be more than 100"
#     elif marks < 0:
#         return "Invalid marks! Cannot be negative"
#     elif marks >= 90:
#         return "A+"
#     elif marks >= 80:
#         return "B+"
#     elif marks >= 70:
#         return "C+"
#     elif marks >= 60:
#         return "D"
#     elif marks <= 60:
#         return "F"

# print("GRADE CALCULATOR")
# while True:
#     student_marks = input("Enter marks (0-100) or 'quit' to exit: ")
#     if student_marks == "quit":
#         print("Goodbye!")
#         break
#     marks=int(student_marks)
#     grade = grader(marks)
#     print(f"Grade: {grade}")
#     print(f"Marks entered: {student_marks}")

# Task 8: Function Collection - Number Properties

# def IsEven(Number):
#     return Number%2==0
# def IsPositive(Number):
#     return Number>0
# def IsPrime(Number):
#     count=0
#     i=1
#     while i<=Number:
#         if Number%i==0:
#             count+=1
#         i+=1
#     if count == 2:
#         return True
#     else:
#         return False
    
# def IsComposite(Number):
#     count = 0
#     i = 1
#     while i <= Number:
#         if Number % i == 0:
#             count += 1
#         i += 1
#     if count > 2:
#         return True
#     else:
#         return False
# while True:
#     print("\n📋 MENU:")
#     print("1 → Check Even or Odd")
#     print("2 → Check Positive or Negative")
#     print("3 → Check if Prime")
#     print("4 → Check if Composite")
#     print("5 → Check Everything!")
#     print("0 → Exit")
   
#     choice = input("\n👉 Pick a number (0-5): ")
   
#     if choice == "0":
#         print("👋 Bye bye! Thanks for using Number Checker!")
#         break
   
#     if choice in ["1", "2", "3", "4", "5"]:
#         number = int(input("🔢 Enter your number: "))
#         print(f"\n✨ Checking number {number}...")
       
#         if choice == "1":
#             if IsEven(number):
#                 print(f"✅ {number} is EVEN!")
#             else:
#                 print(f"✅ {number} is ODD!")
               
#         elif choice == "2":
#             if IsPositive(number):
#                 print(f"✅ {number} is POSITIVE!")
#             else:
#                 print(f"✅ {number} is NEGATIVE or ZERO!")
               
#         elif choice == "3":
#             if IsPrime(number):
#                 print(f"✅ {number} is PRIME!")
#             else:
#                 print(f"✅ {number} is NOT prime!")
               
#         elif choice == "4":
#             if IsComposite(number):
#                 print(f"✅ {number} is COMPOSITE!")
#             else:
#                 print(f"✅ {number} is NOT composite!")
               
#         elif choice == "5":
#             print(f"🔍 FULL REPORT for {number}:")
#             print(f"📊 Even or Odd: {'EVEN' if IsEven(number) else 'ODD'}")
#             print(f"📊 Sign: {'POSITIVE' if IsPositive(number) else 'NEGATIVE/ZERO'}")
#             print(f"📊 Prime: {'YES' if IsPrime(number) else 'NO'}")
#             print(f"📊 Composite: {'YES' if IsComposite(number) else 'NO'}")
   
#     else:
#         print("❌ Oops! Please pick 0, 1, 2, 3, 4, or 5!")
#     input("\n⏸️  Press ENTER to continue...")
#     print("\n" + "=" * 40)
