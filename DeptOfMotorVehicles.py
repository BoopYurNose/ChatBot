import RegisteredVehicles as RegVehicles

import LoginInfo as ListStore
#BTW I originally stored this on a local file. I had to move it to a repo to submit this


RegisteredVehiclesList = RegVehicles.RegisteredVehicles

LoginInformation = ListStore.LoginInfo


UserOptions = [
    "Login",
    "SignOut",
    "RegisterNewVehicle",
    "RegisteredVehicles",
    "Quit",
]

CarBrandChoices = [ #Not really sure if its worth going thru the time to specify the car brands you can choose for when your registering your vehicle. (probably not so I might not add this idk)

]

'''Zachary Note:
I've learnt that using dictionaries only indexed based is a lot less efficient than using key names (like string names instead)
You still have dictionaries in your Lists but they're index based and don't have key names in them for some reason.
Your much better off using dictionaries with key names when your for example (trying to reference a username in a dictionary List)
indexing also works but it's better for other use cases. In this case you should've used key names in your dictionaries'''


# Bolean Values
UserSignedInBol = False

#Username logged in variable
UsernameLoggedIn = ""

def RegisterNewVehiclesFunction():
    if UserSignedInBol == True:
        UserBrand = input("Type a brand:")
        UserColor = input("Type a color:")        
        UserModel = input("Type a model:")
        UserYear = input("Type a year:")

        new_vehicle = [UserBrand, UserColor, UserModel, UserYear, UsernameLoggedIn]
        RegisteredVehiclesList.append(new_vehicle)
        print("Vehicle registered going back to MainMenu")
        StartChat()
    else:
        print("You must be signed in to register a new vehicle under your name. Going back to MainMenu")
        StartChat()

def SignOutFunction():
    global UserSignedInBol

    if UserSignedInBol == True:
        print("Are you sure you want to logout? \n Yes \n No")
        UserChoice = input()
        if UserChoice != "No" and UserChoice != "Yes":
            print("Sending you back to MainMenu. Try again and just pick Yes or No")
        elif UserChoice == "No":
            print("No worries you will stay logged in. Going back to MainMenu.")
            StartChat()
        elif UserChoice == "Yes":
            UserSignedInBol = False
            print("You have been signed out. Going back to Main Menu")
            StartChat()

def LoginFunction():
    global UsernameLoggedIn
    global UserSignedInBol
    if UserSignedInBol == False:
        print("\nwelcome to the Login page please type in your username and password if you want to go back to the MainMenu for any reason just type quit on username input or password input and nothing else \n")
        UsernameInput = input("Username: \n")

        UserPasswordInput = input("Type in the password: \n")

        if UsernameInput == "quit" or UserPasswordInput == "quit":
            print("\nGoing back to MainMenu \n")
            return StartChat()
    
        for Info in LoginInformation:
            UsernamesList = Info[0]
            if UsernameInput == UsernamesList:
                print(f"the username {UsernameInput} was found in our system\n")
                for Table in Info:
                    UserPassword = Info[1] # looking back using indexing instead of string keys made this actually so much harder and confusing than it had to be lmfao 
                    if UserPasswordInput == UserPassword:
                        print("Success you are now logged in\n")
                        UserSignedInBol = True
                        UsernameLoggedIn = UsernameInput
                        return StartChat()
                
                print("That was not the correct password\n")
            
            
        
        print(f"That login information is not correct in our system. Sorry, going back to MainMenu")
        return StartChat()
    else:
        print("You are already signed in. If you want to sign out pick the SignOut option in the main menu. Going back to MainMenu")
        StartChat()

    


def VehicleRestrationFunction():
    if UserSignedInBol == False:
        print("You need to be logged in to view your registered vehicles. \nI will send you back to the StartChat, and from there you need to choose login as your option. \nI am sending you back there now \n")
        StartChat()
    else:
        print("Welcome to the vehicle registration you currently have \n")
        for UsernameIdentify in RegisteredVehiclesList:
            if UsernameLoggedIn == UsernameIdentify[4]:
                print(f"Brand: {UsernameIdentify[0]}")
                print(f"Color: {UsernameIdentify[1]}")
                print(f"Model: {UsernameIdentify[2]}")
                print(f"Year: {UsernameIdentify[3]}")
                print("\n")

        print("Going back to the MainMenu")
        StartChat()
                





def StartChat():
    print("\nᕦ(⩾﹏⩽)ᕥ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ᕦ(⩾﹏⩽)ᕥ\n")
    print("Welcome user to the Department of motor vehicles.\n I am a chatbot to assist you with the listed things below! \nSimply just type one of these options provided and we can get into specifics on how to resolve them!")
    for Choice in UserOptions:
        print(f"Options: {Choice}")

    UserInput = input()

    while UserInput not in UserOptions:
        print("Try again you need to type in a valid option. Otherwise I can't help you")
        UserInput = input()

    if UserInput == "Login":
        LoginFunction()
    elif UserInput == "RegisteredVehicles":
        VehicleRestrationFunction()
    elif UserInput == "SignOut":
        SignOutFunction()
    elif UserInput == "RegisterNewVehicle":
        RegisterNewVehiclesFunction()
    elif UserInput == "Quit":
        print("Goodbye user!")
        return




StartChat()