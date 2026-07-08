classes = ["Brawler",
           "Knight",
           "Archer",
           "Gunner",
           "Assassin",
           "Mage",
           "Lancer",
           "Sentinel",
           "Smasher",
           "Quickshot",
           "Thief",
           "Guardian",
           "Duelist",
           "Bomber"]

races = ["Human",
         "Dwarf",
         "Elf",
         "Gnome",
         "Orc",
         "Troll",
         "Robot",
         "Undead",
         "Dragon",
         "Animal",
         "Demon",
         "Angel",
         "Golem",
         "Plant",
         "Giant",
         "Goblin",
         "Gremlin",
         "Hybrid"]

elements = ["Fire",
            "Water",
            "Earth",
            "Air",
            "Ice",
            "Lightning",
            "Nature",
            "Mind",
            "Poison",
            "Time",
            "Light",
            "Sound",
            "Darkness",
            "Spirit",
            "Stellar",
            "Muscle",
            "Metal"]

name = ""
char_class = ""
weapon = ""
race = ""
element = ""
special_skill = ""
skill_info = ""

character = {"Name": name,
             "Class": char_class,
             "Weapon": weapon,
             "Race": race,
             "Element": element,
             "Skill": special_skill,
             "Info": skill_info}

while char_class not in classes or race not in races or element not in elements:
    print("Character creation tool.")
    name = input("Enter a name for your character: ")
    character["Name"] = name
    char_class = input("Enter a character class: ").title()
    if char_class not in classes:
        print("Invalid input!")
    else:
        character["Class"] = char_class
    print("Selecting weapon based on class...")
    if char_class == "Brawler":
        weapon = "Fisticuffs"
        character["Weapon"] = weapon
    elif char_class == "Knight":
        weapon = "Sword"
        character["Weapon"] = weapon
    elif char_class == "Archer":
        weapon = "Bow"
        character["Weapon"] = weapon
    elif char_class == "Gunner":
        weapon = "Bazooka"
        character["Weapon"] = weapon
    elif char_class == "Assassin":
        weapon = "Throwing Stars"
        character["Weapon"] = weapon
    elif char_class == "Mage":
        weapon = "Magic Staff"
        character["Weapon"] = weapon
    elif char_class == "Lancer":
        weapon = "Spear"
        character["Weapon"] = weapon
    elif char_class == "Smasher":
        weapon = "Hammer"
        character["Weapon"] = weapon
    elif char_class == "Sentinel":
        weapon = "Scythe"
        character["Weapon"] = weapon
    elif char_class == "Quickshot":
        weapon = "Dual Pistols"
        character["Weapon"] = weapon
    elif char_class == "Thief":
        weapon = "Dagger"
        character["Weapon"] = weapon
    elif char_class == "Guardian":
        weapon = "Sword and Shield"
        character["Weapon"] = weapon
    elif char_class == "Duelist":
        weapon = "Dual Swords"
        character["Weapon"] = weapon
    elif char_class == "Bomber":
        weapon = "Dynamite"
        character["Weapon"] = weapon
    race = input("Select a race: ").title()
    if race not in races:
        print("Invalid input!")
    else:
        character["Race"] = race
    element = input("Select character element: ").title()
    if element not in elements:
        print("Invalid input!")
    else:
        character["Element"] = element
    print("Getting skill and info based on element...")
    if element == "Fire":
        special_skill = "Fire Wall"
        skill_info = "Summon a wall of fire"
        character.update({"Skill": special_skill, "Info": skill_info})
    elif element == "Water":
        special_skill = "Rain"
        skill_info = "Summon a rain cloud"
        character.update({"Skill": special_skill, "Info": skill_info})
    elif element == "Air":
        special_skill = "Tornado"
        skill_info = "Ride on a tornado"
        character.update({"Skill": special_skill, "Info": skill_info})
    elif element == "Earth":
        special_skill = "Rock and Roll"
        skill_info = "Summon several rolling boulders"
        character.update({"Skill": special_skill, "Info": skill_info})
    elif element == "Nature":
        special_skill = "Leaf Storm"
        skill_info = "Summon a barrage of leaves"
        character.update({"Skill": special_skill, "Info": skill_info})
    elif element == "Lightning":
        special_skill = "Thunderbolt"
        skill_info = "Rain down lightning from the sky"
        character.update({"Skill": special_skill, "Info": skill_info})
    elif element == "Poison":
        special_skill = "Acid"
        skill_info = "Summon puddles of acid"
        character.update({"Skill": special_skill, "Info": skill_info})
    elif element == "Mind":
        special_skill = "Brainstorm"
        skill_info = "Throw an object using telekinesis"
        character.update({"Skill": special_skill, "Info": skill_info})
    elif element == "Ice":
        special_skill = "Frostbite"
        skill_info = "Bite with fangs made of permafrost"
        character.update({"Skill": special_skill, "Info": skill_info})
    elif element == "Muscle":
        special_skill = "Hyper Punch"
        skill_info = "Unleash a powerful punch"
        character.update({"Skill": special_skill, "Info": skill_info})
    elif element == "Spirit":
        special_skill = "Phantom Cloud"
        skill_info = "Become invisible and leave a smoke cloud"
        character.update({"Skill": special_skill, "Info": skill_info})
    elif element == "Metal":
        special_skill = "Iron Pal"
        skill_info = "Summon an ally made from iron"
        character.update({"Skill": special_skill, "Info": skill_info})
    elif element == "Darkness":
        special_skill = "Shadow Rush"
        skill_info = "Dash wish blinding speeds whilst leaving shadow clones"
        character.update({"Skill": special_skill, "Info": skill_info})
    elif element == "Light":
        special_skill = "Prism"
        skill_info = "Summon light crystals"
        character.update({"Skill": special_skill, "Info": skill_info})
    elif element == "Time":
        special_skill = "Reverse"
        skill_info = "Reverse an object time flow"
        character.update({"Skill": special_skill, "Info": skill_info})
    elif element == "Sound":
        special_skill = "Echo"
        skill_info = "Detect with echolocation"
        character.update({"Skill": special_skill, "Info": skill_info})
    elif element == "Stellar":
        special_skill = "Star Strike"
        skill_info = "Summon shooting stars"
        character.update({"Skill": special_skill, "Info": skill_info})

print("Character info:")
print("Name: {}".format(name))
print("Race: {}".format(race))
print("Class: {}".format(char_class))
print("Weapon: {}".format(weapon))
print("Element: {}".format(element))
print("Skill: {}".format(special_skill))
print("Info: {}".format(skill_info))
