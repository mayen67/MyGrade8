#password while loop
#ESPIRITU

#password set
password = "comet12345"

attempt = input("Enter Mayen's password: ")
while attempt != password:
    attempt = input("""Wrong! Try again.
    Enter Mayen's password: """)
    
input("Correct password! You have now accessed Mayen's account.")
