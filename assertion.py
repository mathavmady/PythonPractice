#Assertion

age=20
assert age>=18, "Age must be greater than 18"
print("Eligible")

age=12
assert age>=18, "Age must be greater than 18"
print("Eligible")

#multiple assertion

age=30
mark=85
assert age>=18, "Age must be greater than 18"
assert mark>=50, "Fail"

print("All condition passed")
