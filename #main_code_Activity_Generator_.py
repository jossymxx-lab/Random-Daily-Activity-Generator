#main code start

import random
import json

# Starting activities for the program
default_activities = [
    {"name": "Go for a walk", "category": "Outdoor", "rating": 0, "favorite": False},
    {"name": "Play a video game", "category": "Entertainment", "rating": 0, "favorite": False},
    {"name": "Try a new recipe", "category": "Food", "rating": 0, "favorite": False},
    {"name": "Draw something", "category": "Creative", "rating": 0, "favorite": False},
    {"name": "Watch a movie", "category": "Entertainment", "rating": 0, "favorite": False},
    {"name": "Try a new resturant", "category": "Food", "rating": 0, "favorite":False},
    {"name": "Play the legend of zelda", "category": "Entertainment", "rating": 0, "favorite":False},
    {"name": "Go Glamping", "category": "Outdoor", "rating": 0, "favorite": False},
    {"name": "Combine all the sodas you have", "category": "Food", "rating": 0, "favorite": False},
    {"name": "Walk your pet in a new place", "category": "Outdoor", "rating": 0, "favorite": False},
    {"name": "Build a miniature of your room", "category": "Creative", "rating": 0, "favorite": False},
    {"name": "Play R.E.P.O.", "category": "Entertainment", "rating": 0, "favorite": False},
    {"name": "Have a dance party with friends", "category": "Entertainment", "rating": 0, "favorite": False},
    {"name": "Do that homework you have been avoiding", "category": "Creative", "rating": 0, "favorite": False},
    {"name": "Bidazzle an applience", "category": "Creative", "rating": 0, "favorite": False},
    {"name": "Watch sunrise on the reeping", "category": "Entertainment", "rating": 0, "favorite": False},
    {"name": "Play a sport", "category": "Outdoor", "rating": 0, "favorite": False},
    {"name": "Go to your local park", "category": "Outdoor", "rating": 0, "favorite": False},
    {"name": "Learn how to break into your own house", "category": "Outdoor", "rating": 0, "favorite": False},
    {"name": "learn to cook", "category": "Food", "rating": 0, "favorite": False},
    {"name": "Learn about something unsettleing", "category": "Creative", "rating": 0, "favorite": False},
    {"name": "Watch creepy pasta", "category": "Entertainment", "rating": 0, "favorite": False},
    {"name": "Do finger painting", "category": "Creative", "rating": 0, "favorite": False},
    {"name": "Go Ghost hunting", "category": "Outdoors", "rating": 0, "favorite": False},
    {"name": "Burn a village down (In minecraft)", "category": "Entertainment", "rating": 0, "favorite": False},
    {"name": "hikaru dorodango", "category": "Creativity", "rating": 0, "favorite": False},
    {"name": "Pack up your belongings and just leave civilization behind", "category": "Outdoor", "rating": 0, "favorite": False},
    {"name": "Play Roblox", "category": "Entertainment", "rating": 0, "favorite": False},
    {"name": "Touch grass", "category": "Outdoor", "rating": 0, "favorite": False},
    {"name": "Become a femboy", "category": "Creative", "rating": 0, "favorite": False},
    {"name": "Dress in drag", "category": "Creative", "rating": 0, "favorite": False},
    {"name": "Take someones car key fob battery out and watch them try to unlock their car", "category": "Entertainment", "rating": 0, "favorite": False},
    {"name": "Apply to Harvord Just to get rejected", "category": "Entertainment", "rating": 0, "favorite": False},
    {"name": "Workout and get buff", "category": "Outdoor", "rating": 0, "favorite": False},
    {"name": "Gamble your life savings on Black", "category": "Entertainment", "rating": 0, "favorite": False},

]
#Test 1 section####################################################
def load_activities():
    try:
        with open("activities.json", "r") as file:
            activities = json.load(file)
        if isinstance(activities, list):
            return activities
#for when a save fails to load 
        print("Saved data was not in the pefered format. Loading default format.")
        return default_activities.copy()
    except FileNotFoundError:

        return default_activities.copy()
    except json.JSONDecodeError:
#when reading a save fails 
        print("There was a problem reading your saved data. OOPS")
        return default_activities.copy()
    #DOES IT WORK? yes
#####################################################################
#Test 2 #############################################################
# Save activities to the for later
def save_activities(activities):
    with open("activities.json", "w") as file:
        json.dump(activities, file, indent=4)
    #DOES IT WORK? yes 
####################################################################
#Test 3#############################################################
# Display all activities and there are a LOT of them 
def view_activities(activities):
    if len(activities) == 0:
        print("\nThere are no activities yet.")
        return

    print("\n--- All Activities ---")

    for number, activity in enumerate(activities, start=1):
        print(f"{number}. {activity['name']} ({activity['category']})")
            #DOES IT WORK? yes 
#######################################################################
# Test 4 ##############################################################
# Generate a random activity for the user
def generate_activity(activities, previous_activity):
    if len(activities) == 0:
        print("\nThere are no activities to choose from.")
        return previous_activity

 # Avoid choosing the same activity twice in a row because that is boring and defeats the point of this 
    available = []

    for activity in activities:
        if activity["name"] != previous_activity or len(activities) == 1:
            available.append(activity)

    # Higher ratings make activities more likely to be selected therefore the chnaces increase that they will get picked 
    weights = []
#adds likes to an activity which will give it more weight 
    for activity in available:
        weights.append(activity["rating"] + 1)

    chosen_activity = random.choices(
        available, weights=weights, k=1
    )[0]

    print("\nYour mystery activity is:")
    print(chosen_activity["name"])
    print("Category:", chosen_activity["category"])

    return chosen_activity["name"]
    #DOES IT WORK? yes 
################################################################################
# Test 5 #######################################################################
# Add a new activity this is so the user can have their own fun on top of ours 
def add_activity(activities):
    name = input("\nEnter the activity name: ").strip()
#for if someone tries to make a NOTHINg activity 
    if name == "":
        print("Activity name cannot be empty please try again!")
        return

    category = input("Enter the activity category: ").strip()
#same reason as for the activity being blank
    if category == "":
        print("Category cannot be empty please try again!")
        return
#new thing gets added to the list making the list longer then it was 
    new_activity = {
        "name": name,
        "category": category,
        "rating": 0,
        "favorite": False
    }

    activities.append(new_activity)
    print("Activity added successfully! Yipppeeee ")
    #DOES IT WORK? yes 
################################################################################
#Test 6 ########################################################################
# Rate an activity PLEASE
def rate_activity(activities):
    if len(activities) == 0:
        print("\nThere are no activities to rate")
        return

    view_activities(activities)
#phrase to raigebat or scare someone for fun
    try:
        choice = int(input("\nWhich activity would you like to rate? Please choose wisely as it can never be taken back "))

        if choice < 1 or choice > len(activities):
            print("Please enter a valid activity number.")
            return
#The ulimate opinon based system ever 
        print("\n1. Would never do again I hated it")
        print("2. EH it was fine I guess")
        print("3. Yes I loved this so much I would marry it")

        rating = int(input("Enter your rating: "))

        if rating == 1:
            activities[choice - 1]["rating"] = max(
                0, activities[choice - 1]["rating"] - 1
            )
        elif rating == 2:
            pass
        elif rating == 3:
            activities[choice - 1]["rating"] += 1
        else:
            print("Please enter 1, 2, or 3.")
            return
#more ragbait or joy bepending on what happens 
        print("Your rating has been saved! Yippeee")

    except ValueError:
        print("Please enter a number Geez is it THAT hard.")
        #DOES IT WORK? yes 
#####################################################################################
# Test 7 ############################################################################
# Mark or unmark an activity as a favorite GASP
def change_favorite(activities):
    if len(activities) == 0:
        print("\nThere are no activities to favorite. It looks like you like nothing")
        return

    view_activities(activities)
#the chooseing of an activity number for the people 
    try:
        choice = int(input("\nChoose an activity number: "))

        if choice < 1 or choice > len(activities):
            print("Please enter a valid activity number.")
            return

        activity = activities[choice - 1]
        activity["favorite"] = not activity["favorite"]

        if activity["favorite"]:
            print("Added to favorites! YAY ")
        else:
            print("Removed from favorites! BOO")

    except ValueError:
        print("Please enter a number. BRUH")
        #DOES IT WORK? yes 
################################################################################
# Test 8 #######################################################################
# Display favorite activities that are LIKED by the user
def view_favorites(activities):
    print("\n--- Your Favorite Activities ---")

    found_favorite = False

    for activity in activities:
        if activity["favorite"]:
            print("-", activity["name"])
            found_favorite = True
#if they have no favorites and hate us 
    if not found_favorite:
        print("You have not added any favorites yet and that makes me sad")
        #DOES IT WORK?
###############################################################################
# Test 9 ######################################################################
# Main program
def main():
    activities = load_activities()
    previous_activity = None

    print("****==~==========================~==****")
    print("*^*^*^ RANDOM DAILY GENERATOR *^*^*^")
    print("****==^==========================^==****")

    running = True

    while running:
        print("\nWhat would you like to do?")
    #the boron fixer in action
        print("1. Generate a random activity")
        print("2. View all activities")
        print("3. Add a new activity")
        print("4. Rate an activity")
        print("5. Add or remove a favorite")
        print("6. View favorite activities")
        print("7. Quit")

        choice = input("\nEnter your choice: ")

        if choice == "1":
            previous_activity = generate_activity(
                activities, previous_activity
            )
#takes uesr to the part of the code that they desire or choose or whatever
        elif choice == "2":
            view_activities(activities)

        elif choice == "3":
            add_activity(activities)
            save_activities(activities)

        elif choice == "4":
            rate_activity(activities)
            save_activities(activities)

        elif choice == "5":
            change_favorite(activities)
            save_activities(activities)

        elif choice == "6":
            view_favorites(activities)
#yell at the user
        elif choice == "7":
            save_activities(activities)
            print("\nThanks for using the Daily activity generator now go thouch some grass")
            running = False

        else:
            print("Invalid choice. Please enter a number from 1 to 7. PLEASE")


# Start the program 
main()
    #DOES IT WORK? yes 
############################################################################################