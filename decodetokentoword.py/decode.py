from transformers import AutoTokenizer

# Load the Gemma tokenizer (no need to load the huge 7b model!)
tokenizer = AutoTokenizer.from_pretrained("google/gemma-7b")

# The secret code you have
ids = [2, 17534, 496, 1144, 12586, 227333]

# Decode it back to text
print(tokenizer.decode(ids))