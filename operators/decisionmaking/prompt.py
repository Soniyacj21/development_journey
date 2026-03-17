prompt=input("Enter prompt :")
match prompt:
    case "start":print("System starting....")
    case "stop" :print("Systme stoping !!!")
    case "restart" :print("system restarting !!!")
    case _:print("invalid..")