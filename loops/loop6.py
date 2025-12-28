flavours = ["vanilla", "chocolate", "strawberry"]

for flavour in flavours:
    if flavour == "vanilla":
        continue
    if flavour == "discontinued":
        break
    print (f"{flavour}displaying flavour")

print("all done")