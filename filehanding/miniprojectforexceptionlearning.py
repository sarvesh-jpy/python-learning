class invalidchaierror(Exception): pass

def bill(flavor,cup):
    menu = {"masal" : 20, "ginger" : 335}
    try :
        if flavor not in menu:
            raise invalidchaierror("that chai is not avaiable")
        
        if  not isinstance(cup, int):
            raise TypeError("the no of cup much be an integer")

        total = menu[flavor] * cup
        print(f"your bill for {cup} cups for {flavor} chai: rupess {total}")

    except Exception as e:
        print("error:", e)
    finally :
        print("thank u for visiting")

print ("masal",90)
print("ginger", "three")

        


      

