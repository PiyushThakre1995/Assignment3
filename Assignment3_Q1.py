#User defined - means defined by developer/User
#Starts with def keyword- means defination

def Multiplication(No1, No2):
    return No1 * No2


def main():
   A=int(input("Enter the first number:"))
   B=int(input("Enter the second number:"))
   Ret1= Multiplication(A,B)
   print("Multiplication is :", Ret1)


if __name__ == "__main__":
    main()