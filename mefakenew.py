# # 1 import random module
# import random

# #2 create subject

# subjects =[]

# actions=[]

# places_or_things=[]

# #append section 
# subjects.append(input("enter subjects"))
# subjects.append(input("enter subjects"))
# actions.append(input("enter actions"))
# actions.append(input("enter actions"))
# places_or_things.append(input("enter places or things"))
# places_or_things.append(input("enter places or things"))
# # 3 start the headline generation loop
# while True:
#     subject = random.choice(subjects)
#     action =random.choice(actions)
#     places_or_thing =random.choice(places_or_things)

#     headline= f"Breaking News:{subject} {action} {places_or_thing}"
#     print("\n" + headline)

#     user_input = input("\n do you want another headling(yes,no)").strip().lower()
#     if user_input=="no":
#         break

# # print goodbye message
# print("\n Thanks for using the Fake news Headline Generator .Have a fun day")


import random
subjects=[]
actions=[]
places_or_things=[]

num_subject=int(input("How many subjects do you want to enter? .."))
num_action=int(input("How many action do you want to enter? "))
num_places_or_thing=int(input("How many place or things do you want to enter"))

print("\n Enter Subjects")
for i in range(num_subject):
    subjects.append(input(f"Subject{i+1}:"))

for i in range(num_action):
    actions.append(input(f"Action {i+1}:"))

for i in range(num_places_or_thing):
    places_or_things.append(input(f"Place or Things{i+1}:"))

while True:
    subject = random.choice(subjects)
    action= random.choice(actions)
    places_or_thing= random.choice(places_or_things)

    headline = f"Breaking News: {subject} {action} {places_or_thing}"
    print(headline)
    user_input=input("\nDo you want another headline? (yes/no): ").strip().lower()
    if user_input=="no":
        break

print("\nThanks for using the Fake News Headline Generator. Have a fun day!")