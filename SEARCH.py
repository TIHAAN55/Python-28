my_tuple = (2984, 7890, 9055, 3940)

user_choice = int(input("Enter a tuple object number."))

if user_choice == 0:
    print(my_tuple[0])
if user_choice == 1:
    print(my_tuple[1])
if user_choice == 2:
    print(my_tuple[2])
if user_choice == 3:
    print(my_tuple[3])
elif user_choice > 3:
    print("This is not applicable.")