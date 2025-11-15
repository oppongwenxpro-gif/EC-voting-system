print("="*80)
print("ELECTORAL COMMISSION - VOTING ELIGIBILITY CHECK")
print("="*80)
name = input("What is your name? ").title()
age = int(input("What is your age? "))
nationality = input("What is your nationality? ").lower()

if age >= 18 and nationality == 'ghanaian':
    eligible = True
else:
    eligible = False
if eligible:
    print(f"Congratulations {name}, you are eligible for voting!")
    print(f"Age: {age} years")
    print(f"Nationality: {nationality}")
else:
    print(f"Sorry {name}, you are not eligible for voting")
    print(f"Your age is below the legal requirement: {age} years")
