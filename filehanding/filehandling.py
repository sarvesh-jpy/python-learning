#file = open("order.txt", "w")
#try :
 #   file.write("masal chai - 2cup")
#finally:
#    file.close()


with open("order.txt", "w") as file :
    file.write("geiger tea - 4cup")

with open("order.py", "w") as file:
    file.write("print hello")
