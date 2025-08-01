
print("-------------------------")
print("---Student Information---")
print("-------------------------")

student = []
Bool = True

while Bool:
    sName = input("\nEnter Student name: ")
    if sName.lower() != "done":
        sAge = int(input("Enter Student age: "))
        sGrade = float(input("Enter Student grade: "))
        student.append((sName, sAge, sGrade))
    else:
        print("----Student Record----")
        for x in student:
            sName, sAge, sGrade = x
            print(f"Name: {sName}, Age: {sAge}, Grade: {sGrade: .2f}")
        break

