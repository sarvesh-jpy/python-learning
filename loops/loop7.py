staff = [("John", "Manager"), ("Jane", "Developer"), ("Doe", "Designer")]

for name, position in staff:
    if position == "Developer":
        print(f"{name} is a Developer, skipping further processing.")
        continue
    print(f"Processing {name}, who is a {position}.")
    if position == "designer":
        break

else:
    print("All staff processed.")


