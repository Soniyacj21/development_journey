fr1=open("language_fundamentals\\file\\all_stud.txt","r")
fr2=open("language_fundamentals\\file\\passed_stud.txt","r")
all_students_list= [line.rstrip("\n") for line in fr1]
passed_students_list= [line.rstrip("\n") for line in fr2]

print("all",all_students_list)
print("passed",passed_students_list)
failed_stud=set(all_students_list).difference(passed_students_list)
print("failed",failed_stud)