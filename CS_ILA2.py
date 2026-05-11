#len()
melist=["M","a","y","e","n"]

x=len(melist)

print(x)

#type()
a=('m','a','y','e','n')
b="Mayen"
c=9

x=type(a)
y=type(b)
z=type(c)

print(f"""x={x}
y={y}
z={z}""")

#max()
x=max(5,9)

print(x)

#min()
x=(5,9)

print(x)

#range()
x=range(5,10)

for n in x:
    print(n)

#sum()
numbers=(1,2,3,8)

x=sum(numbers)
print(x)

#input()
myname=input("Enter my name: ")
print(f"Okay, I am now {myname}!")

#round()
x=round(14.51498786,2)
print(x)

#int()
age=int(input(f"{myname}'s birthday is soon. How old is {myname} right now? Enter: "))
age=age+1
print(f"{myname} is turning {age} years old soon!")

#print()
bday="9/5/2011"
print(f"{myname}'s birthday is on {bday}.")
