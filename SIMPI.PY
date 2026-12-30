def simpleinterest(principal, rate, time):
    return (principal * rate * time) / 100

num = float(input("Enter the principal amount: "))
rate = float(input("Enter the rate of interest: "))
time = float(input("Enter the time in years: "))

print(simpleinterest(num, rate, time))