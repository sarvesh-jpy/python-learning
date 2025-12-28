chai_menu = {"Masala Chai": 50, "Ginger Chai": 60, "Cardamom Chai": 70}

try:
    chai_menu["Tulsi Chai"]
except KeyError:
    print("Tulsi Chai is not available in the menu.") 

print("Available Chai Varieties:")