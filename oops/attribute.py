class chai:
    temperature = "hot"
    strength = "strong"

cutting = chai()
print(cutting.temperature)

cutting.temperature = "mild"
cutting.cup = "samall"
print("After changing",cutting.temperature)
print("direct look into the class", chai.temperature)


del cutting.temperature
print(cutting.temperature)