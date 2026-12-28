# 6.6 Logical operators
age = 20
has_id = True
is_member = False

if age >= 18 and has_id:
    print("You can enter.")

if is_member or age >= 21:
    print("You get a discount.")

if not is_member:
    print("Please buy a ticket.")
