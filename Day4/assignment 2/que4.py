#Q4. Employee Salary Calculator
#Write a function calculate_salary() without any parameters.
#Inside the function:
#Store basic salary, HRA, and DA in variables.
#Calculate:
#HRA = 20% of basic salary
#DA = 10% of basic salary
#Gross Salary = Basic + HRA + DA
#If gross salary is greater than ₹50,000, calculate a bonus of 5%.
#Otherwise, bonus is 2%.
#Print the basic salary, gross salary, bonus, and final salary.

def calculate_salary():
    basic = float(input("Enter basic salary : "))
    hra = basic  * 20/100
    da = basic  * 10/100
    gross  = basic + hra + da

    if gross > 50000:
       bonus = gross  * 5/100
    else:
       bonus = gross * 2/100

    final_salary = gross + bonus 

    print("basic salary = ", basic )
    print("HRA =",hra)
    print("DA =",da)
    print("gross salary =",gross)
    print("bonus =",bonus )
    print("final salary =",final_salary)
calculate_salary()