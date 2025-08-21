# importing moduls
import Addition
import subtraction
import multification
import division
import modulus
operations =(
    "1.Addition \n",
    "2.subtraction \n",
    "3.multification \n",
    "4.division\n",
    "5.modulus \n"
    )



#main function
if __name__ == "__main__":
    print(*operations)
    choice = int(input("please select your operation:"))
    if choice == 1:
        a,b = map(int,input("please enter two values with spaces:").split())
        res =Addition.add(a,b)
        print("sum of two numbers is:",res)
    elif choice == 2:
        a,b = map(int,input("please enter two values with spaces:").split())
        res =subtraction.sub(a,b)
        print("subtraction of two numbers is:",res)
    elif choice == 3:
        a,b = map(int,input("please enter two values with spaces:").split())
        res =multification.mul(a,b)
        print("multification of two numbers is:",res)
    elif choice == 4:
        a,b = map(int,input("please enter two values with spaces:").split())
        res =division.div(a,b)
        print("division of two numbers is:",res) 
    elif choice == 5:
        a,b = map(int,input("please enter two values with spaces:").split())
        res =modulus.mod(a,b)
        print("modulus of two numbers is:",res) 
    else:
        print("please select in between 1 - 5")    




