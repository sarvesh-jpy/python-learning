tea_stall = input("what size cup do you want? S, M, or L: ").upper()
if tea_stall == "S":
      print("price = 10")
elif tea_stall == "M":price = 15
elif tea_stall == "L":price = 20
else:
    price = 0
    print("Invalid size selected.")