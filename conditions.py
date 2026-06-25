

# 1.

age=23
if age>=18:
    print("Eligibel to vote")
else:
    print("not eligibel to vote")

# 2

num=int(input("enter marks:"))
if num>=90:
    print("grade:A")
elif num>=80:
    print("grade:B")
elif num>=70:
    print("grade C")
elif num>=60:
    print("grade D")
else:
    print("grade F")

# 3.

num1=int(input("Enter first number:"))
num2=int(input("Enter second number:"))
print("\nchoose an operation:")
print("1. addition(+)")
print("2. subtraction(-)")
print("3. multiplication(*)")
print("4. division(/)")
choice=input("Enter your choice(1/2/3/4):")
if choice=='1':
    result=num1+num2
    print("resule:", result)
elif choice=='2':
    result=num1-num2
    print("result:", result)
elif choice=='3':
    result=num1*num2
    print("result:", result)
elif choice=='4':
    result=num1/num2
    print("result:", result)
else:
    print("Invalid choice")

# 4.

num=65
guess=("guess the given number is even or odd").lower()
if num%2==0:
    result="even"
else:
    result="odd"
if guess==result:
    print("correct guess!")
else:
    print("wrong guess!")

