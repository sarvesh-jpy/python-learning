def brew_chai(flavor):
    if flavor not in ["masal", "salas"]:
        raise ValueError("unsopported chai")
    print(f"brewing {flavor}chai")

brew_chai("masal")
      
