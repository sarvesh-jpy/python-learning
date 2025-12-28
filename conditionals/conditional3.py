device_status = "active"
temperature = 38

if device_status == "active" :
    if temperature > 40:
        print("Device is functioning normal!")
    else:
        print("Device is overheating.")
else:
    print("Device is inactive.")
    

