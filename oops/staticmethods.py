class chaiutils:
    @staticmethod
    def clean_ingredients(text):
        [item.strip() for item in text.split(",")]

raw = "water , milk   , ginger,"

cleaned = chaiutils.clean_ingredients(raw)
print(cleaned)


