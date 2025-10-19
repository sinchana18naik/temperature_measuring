temp=float(input("enter the temperature in degree celsius:"))
if temp <20:
    status="cold"
else:
    status="hot"
print(f"temperature:{temp}.c")
print("status:",status)