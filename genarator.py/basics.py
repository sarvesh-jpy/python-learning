def serve_chai():
    yield "cup 1 : masala "
    yield "cup 2 : chai"

total = serve_chai()

for cup in total:
  print(cup)


def get_chai_gen():
   yield "cup1 "
   yield "cup2 "
   yield "cup3 "
chai = get_chai_gen()
print(next(chai))
print(next(chai))
print(next(chai))






