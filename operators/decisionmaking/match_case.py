 #match variable:
  #    case1:
  #      stmt1
  #    case2:
  #      stmt2
  #    case3:
  #      stmt3
  #    case_:
  #      default

day=int(input("Enter Day :"))
match day:
      case 1:
        print("SUNDAY")
      case 2:
        print("MONDAY")
      case 3:
        print("TUESDAY")
      case 4:
        print("WEDNESDAY")
      case 5:
        print("THURSDAY")
      case 6:
        print("FRIDAY")
      case 7:
        print("SATURDAY")
      case _:
        print("INVALID...")


