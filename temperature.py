temp=float(input("enter the temperature in degree celsius:"))
if temp <20:
    status="cold"
elif 20<=temp<=30:
    status="normal"
else:
    status="hot"
fahrenheit=(temp*9/5)+32
print(f"temperature:{temp}.c")
print("status:",status)
print(f"temperature in fahrenheit: {fahrenheit} .f")