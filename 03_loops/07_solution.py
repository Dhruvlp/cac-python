user_input = int(input("Enter number b/w 1 to 10: "))

while (user_input < 0 or user_input > 10):
    user_input = int(input("Enter number b/w 1 to 10: "))

print("Your Input is correct.")

# while True:
#     number = int(input("Enter value b/w 1 and 10: "))
#     if 1 <= number <= 10:
#         print("Thanks")
#         break
#     else:
#         print("Invalid number, try again")