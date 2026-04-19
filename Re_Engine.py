import random
import json

def save_json(data, filename = "rengine.json"):
    with open(filename, "w") as f:
        json.dump(data, f, indent=4)

def load_json(filename="rengine.json"):
        try:
            with open(filename, "r")  as f:
                return json.load(f) 
        except FileNotFoundError:
            return { }
        
print("~~~~~ WELCOME TO THE RECOMMENDATION ENGINE ~~~~~\n")
print("Type 'exit' to end the recommedation engine.")

actions = ["The Bluff", "War Machine", "The Old Guard", "Troll", "Lucy", "Tomb Raider"]
comedys = ["Bridesmaids","Whitcheeks","Jolly LLB", "Nonnas", "Happy Gilmore", "The Interview"]
mysterys = ["The Rip", "Zodiac", "The Wonder","Brick","Revelations"]

user_history = load_json()
last_recommended = user_history.get("last_recommended", [ ])


while True:
    genre = input("What genre do you like the most? (action, comedy, mystery): ").lower()
  
    
    if genre == "action":
        available_action= [movie for movie in actions if movie not in last_recommended]
        
        if available_action:
            newa= random.choice(available_action)   
            last_recommended.append(newa)
            
            print("I recommed",newa,"\n")
        else:
                 print("No new recommedation left.")
    elif genre == "comedy":       
         available_comedy = [movie for movie in comedys if movie not in last_recommended]
         
         if available_comedy:
            newc= random.choice(available_comedy)
            last_recommended.append(newc)
      
            print("I recommend",newc,"\n")
         else:
                 print("No new recommedation left.")
    elif genre == "mystery":
          available_mystery = [movie for movie in mysterys if movie not in last_recommended]
          if available_mystery:
               newm = random.choice(available_mystery)  
               last_recommended.append(newm)
    
               print("I recommend",newm,"\n")  
          else:
               print("No new recommedation left.")    
    elif genre == "exit":
            print("Thanks for choosing our recommendation system.")
            break
    else:
            print("Not in the option.\n")
            
    
        
    
    user_history["last_recommended"] = last_recommended
    save_json(user_history)
        
     
  
        
    
    
 
    
    
        
    