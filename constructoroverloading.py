class Std:
    def __init__(self,name=None,age=None):
        if name and age:
            print(f"Name: {name}, Age: {age}")
        elif name:
            print(f"Name: {name}")
        else:
            print("No details")
s1=Std()
s2=Std("Peg")
s3=Std("Yamu",20)
