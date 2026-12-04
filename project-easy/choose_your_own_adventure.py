#Adventure Game
#above code is a simple text-based adventure game where the player makes choices that affect the outcome of the story. The player can choose to explore different paths, interact with characters, and collect items that may help them in their journey. The game uses input prompts to guide the player through the story and determine the consequences of their actions.
def main():
  print("Welcome to the Adventure Game!")
  player_name = input("What is your name, adventurer? ")
  print(f"Greetings, {player_name}! Your journey begins now.")

  option = input("You wake at the edge of a dark forest. The path splits. You hear a stream to the left and see a faint light to the right. (stream/light): ").lower()
  if option == "stream":
    option = input("A clear stream runs past you. A fishing net lies on the bank, and a wooden bridge crosses the water.(net/bridge):").lower() 
    if option == "net":
      print("You receive: Key")
      option = input("You pull the net from the water and find a small brass key.(Type BRIDGE to continue): ").lower()
      if option == "bridge":
        option = input('A troll blocks the far end of the bridge. "Pay me with a key,answer my riddle!" (key/riddle): ').lower()
        if option == "key":
          print("The Golden Path\nThe sun rises as you step out of the forest. You win!")
        else:
           print("The Long Night\nThe troll laughs as the bridge collapses beneath you. The End.")  
    elif option == "bridge":
      option = input('A troll blocks the far end of the bridge. "Pay me with a key, or answer my riddle!" (key/riddle): ').lower()
      if option == "key":
        print("The Golden Path\nThe sun rises as you step out of the forest. You win!")
      elif option == "riddle":
         print("The Long Night\nThe troll laughs as the bridge collapses beneath you. The End.") 
      else:
        print("You must choose either 'key' or 'riddle'. Please try again.") 
    else:
      print("You must choose either 'net' or 'bridge'. Please try again.")           
  elif option == "light":
    print("YOU receive: Lantern")
    option = input('A silver-haired woman waves you inside. "Take this lantern," she says. "You\'ll need it." (thank/ ask): ').lower()
    if option == "thank":
       option = input('A troll blocks the far end of the bridge. "Pay me with a key, or answer my riddle!" (key/riddle)').lower()
print("Welcome to the Adventure Game!")
player_name = input("What is your name, adventurer? ")
print(f"Greetings, {player_name}! Your journey begins now.")

option = input("You wake at the edge of a dark forest. The path splits. You hear a stream to the left and see a faint light to the right. (stream/light): ").lower()
if option == "stream":
  option = input("A clear stream runs past you. A fishing net lies on the bank, and a wooden bridge crosses the water.(net/bridge):").lower() 
  if option == "net":
    print("You receive: Key")
    option = input("You pull the net from the water and find a small brass key.(Type BRIDGE to continue): ").lower()
    if option == "bridge":
      option = input('A troll blocks the far end of the bridge. "Pay me with a key,answer my riddle!" (key/riddle): ').lower()
      if option == "key":
        print("The Golden Path\nThe sun rises as you step out of the forest. You win!")
      else:
         print("The Long Night\nThe troll laughs as the bridge collapses beneath you. The End.")  
  elif option == "bridge":
    option = input('A troll blocks the far end of the bridge. "Pay me with a key, or answer my riddle!" (key/riddle): ').lower()
    if option == "key":
      print("The Golden Path\nThe sun rises as you step out of the forest. You win!")
    elif option == "riddle":
       print("The Long Night\nThe troll laughs as the bridge collapses beneath you. The End.") 
    else:
      print("You must choose either 'key' or 'riddle'. Please try again.") 
  else:
    print("You must choose either 'net' or 'bridge'. Please try again.")           
elif option == "light":
  print("YOU receive: Lantern")
  option = input('A silver-haired woman waves you inside. "Take this lantern," she says. "You\'ll need it." (thank/ ask): ').lower()
  if option == "thank":
     option = input('A troll blocks the far end of the bridge. "Pay me with a key, or answer my riddle!" (key/riddle):').lower()
     if option == "key":
          print("The Golden Path\nThe sun rises as you step out of the forest. You win!")
     elif option == "riddle":
           print("The Long Night\nThe troll laughs as the bridge collapses beneath you. The End.")  
  elif option == "ask":
     print("YOU receive: Map")
     option = input("The woman draws a map on the floor with charcoal and points north along the river.(north/stay): ").lower()
     if option == "north":
      print("The Golden Path\nThe sun rises as you step out of the forest. You win!")
     elif option == "stay":
      print("The Hidden Village\nYou wake in a village you have never seen and decide to stay. A new beginning.")      
else:
  print("You must choose either 'stream' or 'light'. Please try again.")

if __name__ == "__main__":
  main()
