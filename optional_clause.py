try:
    num=int(input("enter a number:"))
    print(10/num)
except ZeroDivisionError:
    print("cannot divided by zero")
except ValueError:
    print("invalid input")
else:
        print("no exceptions occured")
finally:
    print("done")
