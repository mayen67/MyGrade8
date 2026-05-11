
#hi po this login I made is to be deleted!! (just a reference for how I made it transition to the tutorial just incase it might not make sense)


#assignments + test subjects
user_data = {
    "KEY1" : "VAL1",
    "KEY2" : "VAL2"
    }


#   LOGIN INTERFACE
print("""           |   W E L C O M E   |

  """)
new=input("""    --> SIGN UP   |   LOG IN <--
 | | |
 V V V
 """).upper()

#immediate close
if new!="SIGN UP" and new!="LOG IN":
    print("You're no fun. I'm closing the program now...")

else:
    #    SIGN UP
    if new=="SIGN UP":
        login=input(""" 
ENTER NEW USERNAME: """)

        #    username taken
        while login in user_data.keys():
            login=input(f"""THE USERNAME, {login}, HAS ALREADY BEEN TAKEN.
PLEASE ENTER NEW USERNAME: """)

        print(f"""SUCCESSFULLY ENTERED {login}!
  """)

        password=input("ENTER PASSWORD: ")

        user_data.update({login:password})

        print(f"""

    WELCOME, NEW USER, {login}!""")
    

    #    LOG IN
    elif new=="LOG IN":
        login=input("ENTER USERNAME: ")
        
        #    user not found
        while login not in user_data.keys():
            login=input(f"""THE USERNAME, '{login}', WAS NOT FOUND.
PLEASE TRY ENTERING YOUR USERNAME AGAIN: """)

        check_pass=input("ENTER PASSWORD: ")
        countdown=3 #    no. of tries before closing the program cuz safety reasons
        while check_pass!=user_data.get(login) and countdown>0:
            check_pass=input(f"""WRONG PASSWORD.
TRY AGAIN ({countdown}): """)
            countdown=countdown-1
        if countdown==0 and check_pass!=user_data.get(login):
            print(""" 
 
SORRY, CLOSING THE PROGRAM NOW...""")

        else:
            print(f"""

    WELCOME BACK, {login}!""")




#    TUTORIAL

if new=="SIGN UP":
    tut=input("Would you like a tutorial on how to navigate the app? Input OK if yes. Otherwise, input anything else: ").upper()

    #I'm not really sure what should be included in the tutorial and how some of the modules work so I just made it sequential
    if tut=="OK":
        input(f""" 
Let's explore the main page, {login}!
Press ENTER to continue.""")
        
#   text box
input(""" 
                    -TEXT BOX-
      
In the main page, the Text Boxes allows you to type in:
    --> the ingredients you have
    --> time available
    --> your cooking equipment
Press ENTER to continue.""")

input(""" 
Example input:
    1 Egg, 2 Bread / 10 mins / 1 Pan
Press ENTER to continue.""")

#    allergen button
input(""" 
                    -ALLERGEN BUTTON-
      
If you have allergies, you can use the Allergen Button.
This can filter out recipes with unwanted ingredients like:
    --> Milk
    --> Nuts
    --> Shrimp
Press ENTER to continue.""")

#    search engine
input(""" 
                    -SEARCH ENGINE-
      
Looking for something?
You can look for recipes with the Search Engine like:
    --> Pork Empanada
    --> Adobo
    --> Pancakes
Press ENTER to continue.""")

#    food pages
input(""" 
                    -FOOD PAGES-

From our database, the Food Pages shows you the information of the recipe you searched for.
Pages include:
    --> Ingredients
    --> Time to allot
    --> Instructions
Press ENTER to continue.""")

#    download button + saved recipes
input(""" 
                    -DOWNLOAD BUTTUN AND SAVED RECIPES-

Found a recipe you absolutely love?
Press the Download Button to save it and access it even offline in the Saved Recipes!
Press ENTER to continue.""")

#    end
input(""" 
And that's the tutorial!
      
It's time for you to start cooking. Have fun!""")