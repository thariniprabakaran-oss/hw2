try:
    a=int(input("Enter your age: "))
    if a%2==0:
        print("This age is even")
    else:
        print("This age is odd")
except ValueError:
    print("It is a Value Error.")