signal=input("Enter signal :")
match signal:
    case "red": print("STOP")
    case "green":print("GO")
    case "YELLOW": print("WAIT")
    case _:print("invalid")



