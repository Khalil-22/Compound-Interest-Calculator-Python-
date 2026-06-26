principal=0
rate=0
time=0
while principal<=0:
    principal=float(input("Enter the principle amount: :"))
    if principal<=0:
        print("Principle can't be less than or equal to 0")
print(principal)

while rate<=0:
    rate=float(input("Enter the interest rate: :"))
    if rate<=0:
        print("Rate can't be less than or equal to 0")
print(rate)

while time<=0:
    time=float(input("Enter the time: "))
    if time<=0:
        print("Time can't be less than or equal to 0")
print(time)

amount= principal* pow((1 + rate), time)
print(f"The amount is {amount}")