import art
import random
from game_data import data

def compare(value1,value2):
    if value1>value2:
        return "A"
    return "B"

game_over = False
count=0
while not  game_over:
    selected_items = random.sample(data,2)
    user1 =selected_items[0]
    user2=selected_items[1]
    
    print(art.logo)
    print(f"Compare A: {user1["name"]} , {user1["description"]} , from {user1["country"]}.")
    print(art.vs)
    print(f"Against B: {user2["name"]} , {user2["description"]} , from {user2["country"]}.")
    
    user_input = input("Who has more followers? Type 'A' or 'B':").strip().upper()
    actual_ans = compare(user1["follower_count"],user2["follower_count"])
    if user_input == actual_ans:
        count +=1
        print(f"You are correct , Current Score : {count}")
    else:
        print(f"Sorry you are wrong , final score :{count}")
        game_over=True
