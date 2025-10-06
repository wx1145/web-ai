import random
import time

class SimpleGame:
    def __init__(self):
        self.player_health = 100
        self.player_gold = 50
        self.player_inventory = []
        self.game_over = False
        self.current_room = "start"
        
    def print_slow(self, text):
        \"\"\"Prints text with a delay to create a dramatic effect\"\"\"
        for char in text:
            print(char, end='', flush=True)
            time.sleep(0.03)
        print()
        
    def display_status(self):
        print(f\"\\nHealth: {self.player_health}\")
        print(f\"Gold: {self.player_gold}\")
        print(f\"Inventory: {', '.join(self.player_inventory) if self.player_inventory else 'Empty'}\")
        
    def start_game(self):
        self.print_slow(\"Welcome to the Adventure Dungeon!\")
        self.print_slow(\"You are standing at the entrance of a mysterious dungeon.\")
        self.print_slow(\"Your goal is to find the treasure and escape safely.\\n\")
        
        while not self.game_over:
            if self.current_room == \"start\":
                self.room_start()
            elif self.current_room == \"hallway\":
                self.room_hallway()
            elif self.current_room == \"treasure_room\":
                self.room_treasure()
            elif self.current_room == \"monster_room\":
                self.room_monster()
            elif self.current_room == \"exit\":
                self.room_exit()
                
    def room_start(self):
        print(\"\\nYou are at the entrance. You can:\")
        print(\"1. Enter the dark hallway\")
        print(\"2. Look around\")
        print(\"3. Check status\")
        
        choice = input(\"\\nWhat do you want to do? (1-3): \")
        
        if choice == \"1\":
            self.current_room = \"hallway\"
        elif choice == \"2\":
            self.print_slow(\"You find a rusty sword on the ground.\")
            self.player_inventory.append(\"Rusty Sword\")
            print(\"Rusty Sword added to inventory!\")
        elif choice == \"3\":
            self.display_status()
        else:
            self.print_slow(\"Invalid choice. Please enter 1, 2, or 3.\")
            
    def room_hallway(self):
        print(\"\\nYou are in a dark hallway. You can:\")
        print(\"1. Go deeper to explore\")
        print(\"2. Go back to entrance\")
        print(\"3. Check status\")
        
        choice = input(\"\\nWhat do you want to do? (1-3): \")
        
        if choice == \"1\":
            # Random chance to encounter monster or find treasure room
            if random.choice([True, False]):
                self.current_room = \"monster_room\"
            else:
                self.current_room = \"treasure_room\"
        elif choice == \"2\":
            self.current_room = \"start\"
        elif choice == \"3\":
            self.display_status()
        else:
            self.print_slow(\"Invalid choice. Please enter 1, 2, or 3.\")
            
    def room_treasure(self):
        print(\"\\nYou found a treasure room!\")
        treasure_amount = random.randint(20, 50)
        self.player_gold += treasure_amount
        self.print_slow(f\"You found {treasure_amount} gold coins!\")
        
        # Random chance to find special item
        if random.choice([True, False]):
            special_items = [\"Magic Ring\", \"Health Potion\", \"Ancient Amulet\"]
            found_item = random.choice(special_items)
            self.player_inventory.append(found_item)
            self.print_slow(f\"You also found a {found_item}!\")
            
        print(\"\\nYou can:\")
        print(\"1. Go back to hallway\")
        print(\"2. Search for more treasure\")
        print(\"3. Check status\")
        
        choice = input(\"\\nWhat do you want to do? (1-3): \")
        
        if choice == \"1\":
            self.current_room = \"hallway\"
        elif choice == \"2\":
            # Risk of encountering monster when searching more
            if random.choice([True, False, False]):  # 1 in 3 chance
                self.print_slow(\"You triggered a trap!\")
                damage = random.randint(10, 20)
                self.player_health -= damage
                self.print_slow(f\"You took {damage} damage!\")
                if self.player_health <= 0:
                    self.print_slow(\"You died! Game over!\")
                    self.game_over = True
            else:
                extra_gold = random.randint(5, 15)
                self.player_gold += extra_gold
                self.print_slow(f\"Lucky you! You found an extra {extra_gold} gold coins!\")
        elif choice == \"3\":
            self.display_status()
        else:
            self.print_slow(\"Invalid choice. Please enter 1, 2, or 3.\")
            
    def room_monster(self):
        monster_health = random.randint(20, 40)
        monster_damage = random.randint(10, 25)
        self.print_slow(\"A monster attacks you!\")
        
        while monster_health > 0 and self.player_health > 0:
            print(f\"\\nMonster Health: {monster_health}\")
            print(\"You can:\")
            print(\"1. Attack\")
            print(\"2. Run away\")
            
            choice = input(\"\\nWhat do you want to do? (1-2): \")
            
            if choice == \"1\":
                # Player attacks
                if \"Rusty Sword\" in self.player_inventory:
                    player_damage = random.randint(10, 25)
                else:
                    player_damage = random.randint(5, 15)
                monster_health -= player_damage
                self.print_slow(f\"You deal {player_damage} damage to the monster!\")
                
                # Monster attacks back if still alive
                if monster_health > 0:
                    self.player_health -= monster_damage
                    self.print_slow(f\"The monster attacks you for {monster_damage} damage!\")
                    if self.player_health <= 0:
                        self.print_slow(\"You were defeated by the monster! Game over!\")
                        self.game_over = True
                        break
                else:
                    self.print_slow(\"You defeated the monster!\")
                    gold_reward = random.randint(15, 30)
                    self.player_gold += gold_reward
                    self.print_slow(f\"You found {gold_reward} gold coins from the monster!\")
                    self.current_room = \"hallway\"
            elif choice == \"2\":
                # 70% chance to successfully run
                if random.random() < 0.7:
                    self.print_slow(\"You successfully escaped!\")
                    self.current_room = \"hallway\"
                    break
                else:
                    self.player_health -= monster_damage
                    self.print_slow(f\"Failed to escape! The monster attacks you for {monster_damage} damage!\")
                    if self.player_health <= 0:
                        self.print_slow(\"You were defeated by the monster! Game over!\")
                        self.game_over = True
                        break
            else:
                self.print_slow(\"Invalid choice. Please enter 1 or 2.\")
                
    def room_exit(self):
        self.print_slow(\"You found the exit!\")
        self.print_slow(\"Congratulations! You completed the adventure!\")
        self.print_slow(f\"You finished with {self.player_gold} gold and {self.player_health} health.\")
        self.print_slow(f\"Items in your inventory: {', '.join(self.player_inventory) if self.player_inventory else 'None'}\")
        self.game_over = True

if __name__ == \"__main__\":
    game = SimpleGame()
    game.start_game()