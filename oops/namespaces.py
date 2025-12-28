class chai:
    origin = "india"

print(chai.origin)

chai.is_hot = True
print(chai.is_hot)

masala = chai()
print(f"masala {masala.origin}")
print(f"masala {masala.chai.is_hot}")
masala.is_hot = False

