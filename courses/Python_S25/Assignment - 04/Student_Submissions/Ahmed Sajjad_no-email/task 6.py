import os 
os.system("cls")

def square(number):
    result = number + number
    print("The square is: ", result)
    return result

print("SQUARE CALCULATOR")
num = input("Enter a number: ")
answer = square(num)
print(f"Final answer: {answer}")