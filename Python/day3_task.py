A=str(input("Enter a Character:"))
if A in "aeiou":
    print("Vowels")
else:
    print("Constant")

Month=int(input("Enter a number: "))
if Month == 1:
    print("Janauary")
elif  Month == 2:
    print("Febuary")
elif Month == 3:
    print("March")
elif Month == 4:
    print("April")
elif Month == 5:
    print("May")
elif Month == 6:
    print("June")
elif Month == 7:
    print("July")
elif Month == 8:
    print("August")
elif Month == 9:
    print("september")
elif Month == 10:
    print("October")
elif Month == 11:
    print("November")
elif Month == 12:
    print("December")
else:
    print("It is not month")


User=str(input("Enter a String: "))
if User == 'jan':
    print("January 31")
elif User == 'feb':
    print("Febuary 28")
elif User == 'mar':
    print("March 31")
elif User == 'apr':
    print("April 30")
elif User == 'may':
    print("May 31")
elif User == 'jun':
    print("June 30")
elif User == 'jul':
    print("July 31")
elif User == 'aug':
    print("August 31")
elif User == 'sep':
    print("September 30")
elif User == 'oct':
    print("October 31")
elif User == 'nov':
    print("November 30")
elif User == 'dec':
    print("December 31")
else:
    print("Not a month")