import os 
os.system("cls") 


# balance=int(input("current bank balance: " ))

# currency=input("your currency:" )

# while not (currency =="PKR" or currency=="INR" or currency=="TAKKA" or currency=="USD"):
#     print("wrong info...enter currency again: ")
#     currency=input("your currency: (PKR, TAKKA, INR USD)")


# if (currency=="PKR"):
#     print("your bank balance in INR will be: ", balance*0.3, "INR")
#     print("your bank balance in USD will be: ", balance*0.0035, "USD")
#     print("your bank balance in TAKKA will be: ", balance*0.43, "TAKKA")


# if (currency=="INR"):
#     print("your bank balance in PKR will be: ", balance*3.30, "PKR")
#     print("your bank balance in USD will be: ", balance*0.012, "USD")
#     print("your bank balance in TAKKA will be: ", balance*1.41, "TAKKA")


# if (currency=="TAKKA"):
#     print("your bank balance in INR will be: ", balance*0.71, "INR")
#     print("your bank balance in USD will be: ", balance*0.0082, "USD")
#     print("your bank balance in PKR will be: ", balance*2.34, "PKR")
    

# if (currency=="USD"):
#     print("your bank balance in INR will be: ", balance*86.37, "INR")
#     print("your bank balance in PKR will be: ", balance*284.69, "PKR")
#     print("your bank balance in TAKKA will be: ", balance*121.90, "TAKKA")





# marks=int(input("enter marks: "))

# while (marks>100 or marks<0):
#     print("wrong input...enter marks again: ")
#     marks=int(input("enter marks: "))

# if marks>=90 and marks<=100:
#     print("you got A grade")

# if marks>=80 and marks<=90:
#     print("you got B grade")

# if marks>=70 and marks<=80:
#     print("you got C grade")

# if marks>=60 and marks<=70:
#     print("you got D grade")

# if marks<=60:
#     print("try again....")

# print("bye bye...")





# num=int(input("enter number: "))

# if num<0:
#     print("number is negative")
# if num>0:
#     print("number is positive")
# if num==0:
#     print("number is zero")





# temp=int(input("enter temperature in celcius: "))
# print("temperature in fahrenheit is: ", temp*9/5+32)





# first_num=int(input("enter first number: "))
# second_num=int(input("enter second number: "))
# op=input("choose operation: (+ - * /): ")

# if op=="+":
#     print("result is: ",first_num+second_num)

# if op=="-":
#     print("result is: ",first_num-second_num)

# if op=="*":
#     print("result is: ",first_num*second_num)

# if op=="/":
#     if second_num==0:
#         print("wrong info...")
#     print("result is: ",first_num/second_num)




K=int(input("how many numbers do you want: "))

sum_result=0
product_result=1

for i in range(K):
    print("enter number: ", i+1)
    num=int(input())
    sum_result +=num
    product_result *=num

print("sum is:",sum_result)
print("product is:",product_result)


# num=int(input("enter a number (1-20): "))

# if (num>20 or num<1):
#     print("wrong input...enter number again: ")
# else:
#     for i in range(1,11):
#         print(num, "x", i, "=", num*i)




# num_1=int(input("enter first number: "))
# num_2=int(input("enter second number: "))

# if (num_1>num_2):
#     print("num_1 is maximum!")
# elif (num_1<num_2):
#         print("num_2 is maximum!")    