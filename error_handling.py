try:
    number = int(input("Enter a number: "))
    print("you entered:", number)
except ValueError:
    print("Please enter numbers only.")
finally:
    print("program finished.")    