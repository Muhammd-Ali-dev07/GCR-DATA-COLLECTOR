import os
os.system("cls")

balance=int(input("enter your bank balance: "))
print("you have visa to USD,INR,TAKA")
currency=(input("enter your currency: "))

while not(currency == "USD" or currency == "INR" or currency == "TAKA"):
    print("wrong currency .... enter your currency again... ")
    currency=(input("enter where are you going: "))

if currency == ("USD"):
    print("your balance in USD: ",balance*0.0035)


if currency == ("INR"):
    print("your balance in Indian rupee: ",balance*0.30)   

        
if currency == ("TAKA"):
    print("your balance in Bangladeshi TAKA: ",balance*0.43)   


