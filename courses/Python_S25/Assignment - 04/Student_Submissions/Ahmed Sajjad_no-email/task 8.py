import os
os.system("cls")

def IsEven(choice):
    if choice %2==0:
        return True
    else:
        return False
    
def IsPositive(choice):
    if choice>0:
        return True
    else:
        return False

def IsPrime(choice):
    if choice %2==0:
        return False
    else:
        return True
    
def IsComposite(choice):
    if choice<=1:
        return False
    else:
        return True
    
    if choice%2==0:
        return True
    else:
        return False    




while True:
    print("\n📋 MENU:")
    print("1 → Check Even or Odd")
    print("2 → Check Positive or Negative")
    print("3 → Check if Prime")
    print("4 → Check if Composite")
    print("5 → Check Everything!")
    print("0 → Exit")
   
    choice = input("\n👉 Pick a number (0-5): ")
   
    if choice == "0":
        print("👋 Bye bye! Thanks for using Number Checker!")
        break
   
    if choice in ["1", "2", "3", "4", "5"]:
        number = int(input("🔢 Enter your number: "))
        print(f"\n✨ Checking number {number}...")
       
        if choice == "1":
            if IsEven(number):
                print(f"✅ {number} is EVEN!")
            else:
                print(f"✅ {number} is ODD!")
               
        elif choice == "2":
            if IsPositive(number):
                print(f"✅ {number} is POSITIVE!")
            else:
                print(f"✅ {number} is NEGATIVE or ZERO!")
               
        elif choice == "3":
            if IsPrime(number):
                print(f"✅ {number} is PRIME!")
            else:
                print(f"✅ {number} is NOT prime!")
               
        elif choice == "4":
            if IsComposite(number):
                print(f"✅ {number} is COMPOSITE!")
            else:
                print(f"✅ {number} is NOT composite!")
               
        elif choice == "5":
            print(f"🔍 FULL REPORT for {number}:")
            print(f"📊 Even or Odd: {'EVEN' if IsEven(number) else 'ODD'}")
            print(f"📊 Sign: {'POSITIVE' if IsPositive(number) else 'NEGATIVE/ZERO'}")
            print(f"📊 Prime: {'YES' if IsPrime(number) else 'NO'}")
            print(f"📊 Composite: {'YES' if IsComposite(number) else 'NO'}")
   
    else:
        print("❌ Oops! Please pick 0, 1, 2, 3, 4, or 5!")
    input("\n⏸️  Press ENTER to continue...")
    print("\n" + "=" * 40)
