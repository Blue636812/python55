#_Apple_Fruit=10
# print(_Apple_Fruit)

#data type
# int
# float
# str
# bool

#operators
# birth_year=2005
# current_year=2026
# age=current_year - birth_year
# print(age)

# current_age=21
# maximum_age=60
# estimated_amoumt=100
# total_amount=((maximum_age-current_age)*365)*estimated_amoumt
# print(total_amount)

# current_age=21
# maximum_age=60
# litre_per_day=2
# year_left=maximum_age-current_age
# days=year_left*365
# total_litre=days*litre_per_day
# print(total_litre)

# total_KM=1000
# mileage=20
# petrol_price=102
# fuel_needed=total_KM/mileage
# toatal_cost=fuel_needed*petrol_price
# print(toatal_cost)

# daily_data_usage=2
# day_per_month=30
# monthly_data_usage=day_per_month*daily_data_usage
# print(monthly_data_usage)

# current_age=21
# days=current_age*365
# print(days)

# original_price=1000
# discount_percentage=30
# discount_price=(discount_percentage/100)*1000
# amount=original_price-discount_price
# print(amount)

# x=5
# y=10
# if x>y:
#  print("x is greater than y")
# elif x<y:
#  print("x is less than y")
# else:
#  print("x is equal to y")  


# letter=input("enter=")
# if letter==("a"or"e"or"i"or"o"or"u"):
#     print("it is a vowels")
# else:
#     print("it is a consonents")    


# mark=int(input("enter the mark="))
# if mark==100:
#     print("s")
# elif mark<100 and mark>=90:
#     print("A") 
# elif mark>=80 and mark<=89:
#     print("B")
# elif mark>=70 and mark<=79:
#     print("C")
# elif mark>=60 and mark<=69:
#     print("D")
# elif mark>=50 and mark<59:
#     print("E")       
# else:
#     print("fail")           


# x=float(input("enter the total banana dozen cost="))
# y=float(input("enter the sold cost of banana="))
# profit=(y*12)-x
# if profit > x:
#     print("profit")
# else:
#     print("loss")    


# student_type=input("Enter the student type=")
# if student_type=="mngt ds":
#     tution_fee=float(input("Enter the tution fee="))
#     bus_fee=float(input("Enter the bus fee="))
#     total_fee=tution_fee+bus_fee
#     print(total_fee)
# elif student_type=="mngt hstl":
#     tution_fee=float(input("Enter the tution fee="))
#     hostel_fee=float(input("Enter the hostel fee="))                 
#     total_fee=tution_fee+hostel_fee
#     print(total_fee)  
# else:
#     print("student_type is error")    
    
# limit=10000
# acc_bal=float(input("balance="))
# withdraw_amount=input("Enter the amount=")
# if withdraw_amount>limit:
#     print("withdrawal limit reached ")
# elif withdraw_amount>acc_bal:
#     print("Insufficient balance")
# else:
#     print("error")    


# account_balance = 10000

# ATM_Pin = int(input("Enter the PIN = "))
# if ATM_Pin == 4073:
#     print("continue")
#     withdrawel_amount = float(input("Enter the withdrawel amount : "))
#     if (withdrawel_amount > account_balance) and (withdrawel_amount > 0):
#         print("Insufficient funds or Wrong input")
#     elif withdrawel_amount==0:
#         print("Invalid Amount")    
#     else :
#         print("withdraw Successfull = ",withdrawel_amount)
#         print("Account balance =",account_balance - withdrawel_amount)
# else :
#     print("Wrong PIN")


# Age=int(input("Enter your age"))
# if Age<5:
#     print("Free ticket")
# elif Age<17:
#     print("Child ticket")
# elif Age<60:
#     print("Adult ticket")
# else:
#     print("Senior citizen")            


# show_time=input("Enter the time=")
# Age=(input("Enter your age="))
# morning=-50
# if Age<5:
#     print("Free ticket")
# elif Age<17:
#     print("Child ticket")
#     if show_time==morning:
#         print("you have discount on your ticket")
#     else:
#         print("Normal ticket")    
# elif Age<60:
#     print("Adult ticket")
#     if show_time==morning:
#         print("you have discount on your ticket")
#     else:
#         print("Normal ticket")   
# elif Age>60:
#     print("senior ticket")     
#     if show_time==morning:
#         print("you have discount on your ticket")
#     else:
#         print("Normal ticket") 
# else:
#     print("The ticket is unavailable")        


# LOOP

# sum=0
# for i in range(1,101):
#     if i%2!=0:
#         print(i)
#         sum=sum+i
# print(sum)
                
# for i in range(1,101):
#      if i%2==0:
#         print(i)     
   
# sum=0
# for i in range(1,11):
#     sum=sum+5
#     print(i, "x 5 =" ,sum)

# for i in range(1,10):
#     print("*"*i)

# for i in range(0,10):
#     i=10-i
#     print(i*"*")

# WHILE

# sum=0
# i=1
# while i<=100:
#     if i%2!=0:
#         print(i)
#         sum=sum+i
#     i=i+1
# print(sum)

# sum=0
# i=1
# while i<=100:
#     if i % 2==0:
#         print(i)
#         sum=sum+i
#     i=i+1
# print(sum)

# sum=0
# i=1
# while i<=10:
#     sum=sum+5
#     print(i,'x','5','=',sum)
#     i=i+1

# i=1
# while i<=5:
#     print('*'*i)
#     i=i+1

# i=1
# while i<=5:
#     print('*'*(6-i))
#     i=i+1

Total_seats=30
Available_seat_number=(1,2,5,8,10,12,15,16,18,25)
for i in range(1,31):
      print("please select your seat number:",)
      seat_booking=input("Enter the seat number:")
      if seat_booking==Available_seat_number:
         print("This seat is available")
      else:
         ("This seat is not available")    
    
    