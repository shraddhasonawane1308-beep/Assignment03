# 1. Data Types:

#***********************************************************************

# 1. Find the data type of every value in a mixed list.

list = [10, "shraddha", 21, True,"nashik",2005]

for i in list:
    print(type(i))

#****************************************************************************

# 2. Convert a nested list into a tuple of tuples.

lst = [[1,2], [3,4]]
tup = tuple(tuple(x) for x in lst)
print(tup)

#******************************************************************************

# 3. Remove all duplicate values from a mixed list while preserving the original order.

lst = [1,2,2,3,4,4,5]
new = []
for i in lst:
    if i not in new:
        new.append(i)
print(new)

#************************************************************************************

# 2. Operators:

#*************************************************************************************

# 4. Check whether a number is a power of 2 using operators.

n = int(input("Enter: "))
if n > 0 and (n & (n-1)) == 0:
    print("Yes")
else:
    print("No")

#********************************************************************************

# 5. Swap two numbers using bitwise XOR.

a = int(input("a: "))
b = int(input("b: "))
a = a ^ b
b = a ^ b
a = a ^ b
print("a:", a, "b:", b)

#*****************************************************************************

# 6. Find whether a number is divisible by both 4 and 6 using logical operators.

n = int(input("Enter: "))
if n % 4 == 0 and n % 6 == 0:
    print("Yes")
else:
    print("No")

#********************************************************************************

# 7. Calculate the total electricity bill using different unit rates.

units = int(input("Units: "))
if units <= 100:
    bill = units * 5
elif units <= 200:
    bill = 100*5 + (units-100)*7
else:
    bill = 100*5 + 100*7 + (units-200)*10
print("Bill:", bill)

#*************************************************************************************

# 3. Conditional Statements:

#**************************************************************************************

# 8. Check whether three sides can form a triangle.


a,b,c = map(int, input("3 sides: ").split())
if a+b>c and b+c>a and a+c>b:
    print("Yes")
else:
    print("No")

#******************************************************************************

# 9. Determine the type of triangle (Equilateral, Isosceles, Scalene).

a,b,c = map(int, input("3 sides: ").split())
if a==b==c:
    print("Equilateral")
elif a==b or b==c or a==c:
    print("Isosceles")
else:
    print("Scalene")

#***********************************************************************************88

# 10. Create a simple ATM menu (Withdraw, Deposit, Balance).

bal = 1000
ch = input("W/D/B: ")
if ch == "W":
    amt = int(input("Withdraw: "))
    bal -= amt
elif ch == "D":
    amt = int(input("Deposit: "))
    bal += amt
print("Balance:", bal)

#*****************************************************************************************

# 11. Calculate income tax based on different tax slabs.

income = int(input("Income: "))
if income <= 250000: tax = 0
elif income <= 500000: tax = (income-250000)*0.05
elif income <= 1000000: tax = 12500 + (income-500000)*0.2
else: tax = 112500 + (income-1000000)*0.3
print("Tax:", tax)

#********************************************************************************************

# 12. Create a menu-driven calculator using if-elif.

a = int(input("a: ")); b = int(input("b: ")); op = input("op: ")
if op == "+": print(a+b)
elif op == "-": print(a-b)
elif op == "*": print(a*b)
elif op == "/": print(a/b)

#*****************************************************************************************

# 4. Loops

#*******************************************************************************************

# # 13. Print all prime numbers between 1 and n.

n = int(input("n: "))
for i in range(2,n+1):
    for j in range(2,i):
        if i%j==0: break
    else: print(i, end=" ")

#****************************************************************************************

# 14. Find the factorial of a number using a loop.

n=int(input()); f=1
for i in range(1,n+1): f*=i
print(f)

#************************************************************************************

# 15. Print the Fibonacci series up to n terms.

n=int(input()); a,b=0,1
for _ in range(n): print(a,end=" "); a,b=b,a+b

#**************************************************************************************

# 16. Check whether a number is an Armstrong number.

n=int(input()); s=0; t=n; d=len(str(n))
while t>0: s+= (t%10)**d; t//=10
print("Yes" if n==s else "No")

#**********************************************************************

# 17. Reverse a number and check if it is a palindrome.

n=int(input()); r=0; t=n
while t>0: r=r*10+t%10; t//=10
print("Palindrome" if n==r else "Not")

#***********************************************************************

# 18. Find the Greatest Common Divisor (GCD) of two numbers.

a,b=map(int,input().split())
while b: a,b=b,a%b
print(a)

#***********************************************************************************

# 5. Functions

#************************************************************************************

# 19. Write a function to check if a string is a palindrome.

def pal(s): return s==s[::-1]
print(pal(input()))

#****************************************************************************

# 20. Write a function to count vowels and consonants in a string.
s=input().lower(); v=c=0
for i in s:
    if i in 'aeiou': v+=1
    elif i.isalpha(): c+=1
print("V:",v,"C:",c)

#********************************************************************************

# 21.  Create a function to calculate simple and compound interest.
p=int(input()); r=int(input()); t=int(input())
si=p*r*t/100; ci=p*(1+r/100)**t - p
print("SI:",si,"CI:",ci)

#**************************************************************************************

# 22. Write a function to return all factors of a number.
n=int(input())
for i in range(1,n+1):
    if n%i==0: print(i,end=" ")

#******************************************************************************************

# 23. Write a function to find the second-largest number in a list.
lst=list(map(int,input().split()))
lst=sorted(set(lst)); print(lst[-2])

#**************************************************************************************

# 6. Lists

#******************************************************************************************

# 24.  Merge two lists without duplicates.
a=list(map(int,input().split())); b=list(map(int,input().split()))
print(list(set(a+b)))

#**********************************************************************************************

# 25. Find the second-largest and second-smallest elements.
lst=list(map(int,input().split()))
s=sorted(set(lst)); print(s[1], s[-2])

#***************************************************************************************************

# 26.  Rotate a list to the left by k positions.
lst=list(map(int,input().split())); k=int(input())
print(lst[k:]+lst[:k])

#**********************************************************************************************

# 27. Separate even and odd numbers into two lists.
lst=list(map(int,input().split()))
even=[i for i in lst if i%2==0]; odd=[i for i in lst if i%2!=0]
print(even, odd)

#**********************************************************************************************

# 28. Find the common elements between two lists.
a=set(map(int,input().split())); b=set(map(int,input().split()))
print(a&b)

#********************************************************************************

# 7. Tuples & Sets

#**********************************************************************************

# 29. Count the frequency of each element in a tuple.

t=tuple(map(int,input().split()))
for i in set(t): print(i,":",t.count(i))

#*************************************************************************************

# 30. Find the union, intersection, and difference of two sets.
a=set(map(int,input().split())); b=set(map(int,input().split()))
print("U:",a|b,"I:",a&b,"D:",a-b)

#****************************************************************************************

# 31. Check whether one set is a subset of another.
a=set(map(int,input().split())); b=set(map(int,input().split()))
print("Yes" if a<=b else "No")

#****************************************************************************

# 8. Dictionaries

#****************************************************************************

# 32. Count the frequency of words in a sentence.

s=input().split(); d={}
for i in s: d[i]=d.get(i,0)+1
print(d)

#*********************************************************************

# 33.  Create a dictionary from two lists (keys and values).
keys=input().split(); vals=input().split()
print(dict(zip(keys,vals)))

#***************************************************************************

# 34. Sort a dictionary by its values.
d={'a':3,'b':1,'c':2}
print(dict(sorted(d.items(), key=lambda x:x[1])))

#************************************************************************

# 9. File Handling

#****************************************************************************

# 35. Read a text file and count the number of lines, words, and characters.

with open("test.txt") as f:
    data=f.read()
print("Lines:",len(data.splitlines()),"Words:",len(data.split()),"Chars:",len(data))

#*********************************************************************************

# 36.Copy only the even-numbered lines from one file to another.
with open("a.txt") as f1, open("b.txt","w") as f2:
    for i,line in enumerate(f1,1):
        if i%2==0: f2.write(line)

#*************************************************************************************

# 10. Exception Handling

#*******************************************************************************

# 37. Handle invalid integer input using try-except.

try: n=int(input())
except: print("Invalid")

#*****************************************************************************************

# 38. Handle file-not-found errors while reading a file.

try: open("xyz.txt")
except FileNotFoundError: print("File not found")

#****************************************************************************************

# 11. Modules

#*****************************************************************************************

# 39. Create a random password generator using the random and string modules.
import random,string
chars=string.ascii_letters+string.digits
print(''.join(random.choice(chars) for _ in range(8)))

#********************************************************************************************

# 40.  Use the datetime module to calculate the number of days between two dates.
from datetime import datetime
d1=input("YYYY-MM-DD: "); d2=input("YYYY-MM-DD: ")
d1=datetime.strptime(d1,"%Y-%m-%d"); d2=datetime.strptime(d2,"%Y-%m-%d")
print(abs((d2-d1).days))