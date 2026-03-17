student={"id":101,"name":"manu","coures":"python","mark":45}
print(student["name"])
student["mark"]+=5
student["grade"]="A"
if "attendance" in student:
    print("Exist")
else:
    print("Not Exist")    
print(student)
