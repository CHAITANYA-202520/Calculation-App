#importing modules
import addition
import subtraction
import multiplication
import division
import modulus_division

operations=(
    "1.Addition \n",
    "2.Subtraction \n",
    "3.Multiplication \n",
    "4.Division \n",
    "5.Modulus Division \n"
)





#main function
if __name__ == "__main__":
    print(*operations)
    choice=int(input("Please select your operations:"))
    if choice==1:
        a,b=map(int,input("Please enter two values with space:").split())
        res=addition.add(a,b)
        print("Sum of two numbers is:",res)
    elif choice==2:
        a,b=map(int,input("Please enter two values with space:").split())
        res=subtraction.sub(a,b)
        print("Subtraction of two numbers is:",res)
    elif choice==3:
        a,b=map(int,input("Please enter two values with space:").split())
        res=multiplication.multiply(a,b)
        print("Multiplication of two numbers is:",res)
    elif choice==4:
        a,b=map(int,input("Please enter two values with space:").split())
        res=division.div(a,b)
        print("Division of two numbers is:",res)
    elif choice==5:
        a,b=map(int,input("Please enter two values with space:").split())
        res=modulus_division.modulus(a,b)
        print("Modulus division of two numbers is:",res)
    else:
        print("Please select in between 1-5 ")