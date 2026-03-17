students = {
    "Anu":85,
    "Banu":70,
    "Charlie":90,
    "David":60
}
for name, marks in students.items():
    if marks>75:
        print(name,":", marks)