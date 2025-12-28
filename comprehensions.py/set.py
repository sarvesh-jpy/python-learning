favorite_cahi = ["espresso", "latte", "cappuccino", "mocha","latte"]

unique_favorite = {cahi for cahi in favorite_cahi }
print(unique_favorite)

recipes = {
    "espresso": ["espresso" ,"milk" , "water"],
    "latte": ["espresso", "milk"],
    "cappuccino": ["espresso", "milk", "foam"],
    "mocha": ["espresso", "milk", "chocolate"]

}

common_recipes = {spice for ingredients in recipes.values() for spice in ingredients}

print(common_recipes)