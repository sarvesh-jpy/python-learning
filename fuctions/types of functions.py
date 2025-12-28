def pure_chai(cups):
    return cups * 10

total_chai = 0




def pour_chai(n):
    print(n)
    if n==0:
        return "all cups" 
#return pour_chai(n-1)

print(pour_chai(3))   


chai_types = ["light" , "strong", "flask", "light"]

strong_chai = list(filter(lambda chai : chai == "light",chai_types))


