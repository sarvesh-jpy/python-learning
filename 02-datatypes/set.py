essential_spices = {"onian","ginger"}
optional_spices = {"cloves","ginger"}

all_spices = essential_spices | optional_spices
print(f"all{all_spices}")

common_spices = essential_spices & optional_spices
print(f"all{common_spices}")

only_essential = essential_spices - optional_spices

