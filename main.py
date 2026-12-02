print("Welcem to the pattern generater and number analyzer!")
print()
while True:
    print("Select an option: ")
    print("1. Generate a pattern")
    print("2. Analyze a range of numbers")
    print("3. Exit")
    choice=int(input("Enter the choice:"))
    if choice==1:
        milan=int(input("Enter the number of rows for the pattern: "))
        print()
        print("pattern: ")
        for i in range(1,milan+1):
            print("*"*i)
    elif choice==2:
        total=0
        start=int(input("Enter the start of the range: "))
        end=int(input("Enter the end of the range:"))
        for i in range(start,end+1):
            if i%2==0:
                print(f"number {i} is even")
            else:
                print(f"number {i} is odd")
                total+=i
        print(f"sum of allnumber from {start} to {end} is: {total}")
    elif choice==3:
        print("Exiting the program. Goodbye!")
        break
    else:
        print("Enter number between 1 to 3 only")

            