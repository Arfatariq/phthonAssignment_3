# #checking eve or odd number
# num=int(input('enter a number : '))
# if (num%2==0):
#     print('This is an even number')
# else:
#         print('this is a odd number')
# #positive,negative,or zero number
# num=int(input('enter a number : '))
# if (num>0):
#     print('this is a positive number')
# elif(num==0): 
#     print('zero number')
# else:
#     print('this is a negative number')
#     #chexck the password
# password= "python123"
# var1= input('enter password : ')
# if(var1==password):
#     print('Access Granted')
# else:
#     print('Acess denied')
#     #----MEDIUM LEVEL TASK----------
# num1=int(input('enter a number : '))
# num2=int(input('enter a number : '))
# oper=input('select an operator : +,-,*,/ : ')
# if(oper== '+'):
#     print("sum is :",num1+num2)
# elif(oper=='-'):
#     print('subtarction of 2 numbers is : ',num1-num2)
# elif(oper=='*'):
#         print('multiplication of 2 numbers is : ',num1*num2)
# else:
#         print('division of 2 numbers is : ',num1/num2)

# #	Age Category Finder
# age=int(input('enter your age :'))
# if(age<=13):
#     print('child')
# elif(age>13 and age<20):
#     print('teenager')
# elif(age>20 and age<60):
#     print('adult')
# else:
#     print('senior')

#number guessing me using while loops
# sec_num = 7
# num= int(input("enter a number : "))
# while(num!=sec_num):
#     print('try again')
#     num=int(input('enter a number'))

#     print('You guessed it correct')
#password and username checker
# password= '123455'
# username='Arfa45'
# attempts=0
# max_attempts=3

# while(attempts<max_attempts):
#     user_password= str(input('enter your password : '))
#     user_username=str(input('enter your username :'))

# if(user_password ==password and username==user_name):
#     print('you got it correct')
#     break


# else:
#     print('Incorrect password try again')
#     attempts +=1
# if attempts==max_attempts:
#     print('Account Blocked')
#Atm Menu Stimulator
# balance = int(input("Enter your current balance: "))

# while True:
#     print("\nSelect option:")
#     print("1. Check balance")
#     print("2. Deposit")
#     print("3. Withdraw")
#     print("4. Exit")

#     option = input("Enter option: ")

#     if option == '1':
#         print("Your current balance is:", balance)
#     elif option == '2':
#         amount = int(input("Enter amount to deposit: "))
#         balance += amount
#         print("Amount deposited. New balance:", balance)
#     elif option == '3':
#         amount = int(input("Enter amount to withdraw: "))
#         balance -= amount
#         print("Amount withdrawn. New balance:", balance)
#     elif option == '4':
#         print("Thank you! Exiting...")
#         break
#     else:
#         print("Invalid option! Try again.")
#9.	Multiplication Table Generator (While Loop)
# n= int(input('enter a number : '))
# i=1
# while (i<=10):
#     print('multiplication number of given number is: \n ',n,'*',i ,'=', n*i )
#     i=i+1
#check the password
pwd = input("Enter a password: ")

if len(pwd) >= 8 and any(c.isdigit() for c in pwd) and any(c.isupper() for c in pwd):
    print("Strong Password")
else:
    print("Weak Password")
