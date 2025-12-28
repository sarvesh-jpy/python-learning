class chaicup:
    size = 12

    def describe(self):
        return f"as{self.size}"
    
cup = chaicup()
print(cup.describe())
print(chaicup.describe(cup))


cup_two = chaicup()
cup_two.size = 199

print(chaicup.describe())







